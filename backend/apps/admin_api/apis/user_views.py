"""
Admin User Management ViewSet with Student Telemetry and Manual XP Adjustment.
"""
from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response

from apps.accounts.models import User, UserProfile
from apps.progress.models import StaffXPAuditLog
from apps.progress.services.leveling import calculate_level

from ..serializers.users import (
    AdminAdjustXPInputSerializer,
    AdminUserDetailSerializer,
    AdminUserListSerializer,
    AdminUserUpdateSerializer,
)


class AdminUserViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing users, inspecting student telemetry, and adjusting XP.
    """
    permission_classes = [IsAdminUser]
    http_method_names = ['get', 'patch', 'post']

    def get_queryset(self):
        qs = User.objects.select_related('profile').annotate(
            problems_solved_count=Count('progress_records', filter=Q(progress_records__solved=True), distinct=True)
        )

        search = self.request.query_params.get('search')
        if search:
            qs = qs.filter(
                Q(username__icontains=search) |
                Q(email__icontains=search) |
                Q(profile__display_name__icontains=search)
            )

        is_staff = self.request.query_params.get('is_staff')
        if is_staff is not None:
            qs = qs.filter(is_staff=is_staff.lower() in ('true', '1'))

        is_active = self.request.query_params.get('is_active')
        if is_active is not None:
            qs = qs.filter(is_active=is_active.lower() in ('true', '1'))

        return qs.order_by('-date_joined')

    def get_serializer_class(self):
        if self.action == 'list':
            return AdminUserListSerializer
        elif self.action == 'retrieve':
            return AdminUserDetailSerializer
        elif self.action in ('update', 'partial_update'):
            return AdminUserUpdateSerializer
        return AdminUserDetailSerializer

    def perform_update(self, serializer):
        previous_active = serializer.instance.is_active
        instance = serializer.save()
        if 'is_active' in serializer.validated_data or instance.is_active != previous_active:
            update_fields = []
            if instance.pending_email_verification:
                instance.pending_email_verification = False
                update_fields.append('pending_email_verification')
            if instance.is_active and instance.email_verified_at is None:
                instance.email_verified_at = timezone.now()
                update_fields.append('email_verified_at')
            if update_fields:
                instance.save(update_fields=update_fields)

    @action(detail=True, methods=['post'], url_path='adjust-xp')
    def adjust_xp(self, request, pk=None):
        """
        POST /api/v1/admin/users/<id>/adjust-xp/
        Manually adds or deducts XP for a user and re-computes their level atomically
        under a profile row lock. Records the reason in StaffXPAuditLog only.
        """
        user = self.get_object()
        serializer = AdminAdjustXPInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        xp_delta = serializer.validated_data['xp_delta']
        reason = serializer.validated_data['reason']

        with transaction.atomic():
            profile, _ = UserProfile.objects.select_for_update().get_or_create(user=user)
            previous_xp = profile.total_xp
            new_xp = max(0, previous_xp + xp_delta)
            applied_delta = new_xp - previous_xp

            lvl_info = calculate_level(new_xp)
            old_level = profile.current_level
            profile.total_xp = new_xp
            profile.current_level = lvl_info['level']
            profile.save(update_fields=['total_xp', 'current_level', 'updated_at'])

            StaffXPAuditLog.objects.create(
                user=user,
                adjusted_by=request.user,
                xp_delta=xp_delta,
                applied_delta=applied_delta,
                previous_xp=previous_xp,
                new_xp=new_xp,
                previous_level=old_level,
                new_level=lvl_info['level'],
                reason=reason,
            )

        refreshed_user = self.get_queryset().get(pk=user.pk)
        detail_serializer = AdminUserDetailSerializer(refreshed_user)
        return Response(detail_serializer.data, status=status.HTTP_200_OK)
