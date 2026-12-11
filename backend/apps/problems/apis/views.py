"""
Public API views for browsing and retrieving coding problems.
"""
from django.db.models import F
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from apps.core.pagination import StandardPagination

from ..models import ChapterVideo
from ..selectors.problem_selectors import (
    category_list,
    chapter_list_for_track,
    problem_get_by_slug,
    problem_list,
    tag_list,
)
from ..serializers.input import ChapterListInputSerializer, ProblemFilterInputSerializer
from ..serializers.output import (
    CategoryOutputSerializer,
    ChapterProgressOutputSerializer,
    ProblemDetailOutputSerializer,
    ProblemListOutputSerializer,
    TagOutputSerializer,
)


class ProblemListAPI(APIView):
    """
    Catalog of published coding problems with search and filter capabilities.
    """
    permission_classes = [AllowAny]
    pagination_class = StandardPagination

    @extend_schema(
        summary="List Problems",
        description="Returns paginated list of published coding problems filtered by difficulty, category, level, or search term.",
        parameters=[ProblemFilterInputSerializer],
        responses={200: ProblemListOutputSerializer(many=True)}
    )
    def get(self, request):
        filter_serializer = ProblemFilterInputSerializer(data=request.query_params)
        filter_serializer.is_valid(raise_exception=True)

        is_admin = bool(request.user and request.user.is_authenticated and request.user.is_staff)
        problems = problem_list(filters=filter_serializer.validated_data, is_admin=is_admin)

        paginator = self.pagination_class()
        paginated_problems = paginator.paginate_queryset(problems, request)
        serializer = ProblemListOutputSerializer(paginated_problems, many=True)
        return paginator.get_paginated_response(serializer.data)


class ProblemDetailAPI(APIView):
    """
    Detailed problem statement and public sample test cases.
    Hidden evaluation test cases are strictly excluded.
    """
    permission_classes = [AllowAny]

    @extend_schema(
        summary="Problem Detail",
        description="Retrieves a single problem by slug, including its description, constraints, and public sample test cases.",
        responses={200: ProblemDetailOutputSerializer}
    )
    def get(self, request, slug):
        is_admin = bool(request.user and request.user.is_authenticated and request.user.is_staff)
        problem = problem_get_by_slug(slug=slug, is_admin=is_admin)

        if not problem:
            raise NotFound("Problem not found.")

        serializer = ProblemDetailOutputSerializer(problem)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CategoryListAPI(APIView):
    """
    Lists problem categories with published problem counts.
    """
    permission_classes = [AllowAny]

    @extend_schema(
        summary="List Categories",
        description="Returns all problem categories with their active problem count.",
        responses={200: CategoryOutputSerializer(many=True)}
    )
    def get(self, request):
        categories = category_list()
        serializer = CategoryOutputSerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ChapterListAPI(APIView):
    """
    Lists curriculum chapters for a track with problem totals and per-user solved progress.
    """
    permission_classes = [AllowAny]

    @extend_schema(
        summary="List Track Chapters",
        description="Returns chapters in curriculum order with totals and authenticated user progress for the requested track.",
        parameters=[ChapterListInputSerializer],
        responses={200: ChapterProgressOutputSerializer(many=True)}
    )
    def get(self, request):
        input_serializer = ChapterListInputSerializer(data=request.query_params)
        input_serializer.is_valid(raise_exception=True)

        chapters = chapter_list_for_track(
            track_slug=input_serializer.validated_data['track'],
            user=request.user,
        )
        if chapters is None:
            raise NotFound("Track not found.")

        serializer = ChapterProgressOutputSerializer(chapters, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class TagListAPI(APIView):
    """
    Lists all problem tags.
    """
    permission_classes = [AllowAny]

    @extend_schema(
        summary="List Tags",
        description="Returns all taxonomy tags.",
        responses={200: TagOutputSerializer(many=True)}
    )
    def get(self, request):
        tags = tag_list()
        serializer = TagOutputSerializer(tags, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ChapterVideoReportAPI(APIView):
    """
    Allows authenticated learners to report a broken chapter help video link.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'video_report'

    @extend_schema(
        summary="Report Broken Chapter Video",
        description="Increments report_count for an active chapter video.",
        responses={200: {'type': 'object'}},
    )
    def post(self, request, video_id):
        updated = ChapterVideo.objects.filter(id=video_id, is_active=True).update(
            report_count=F('report_count') + 1
        )
        if not updated:
            raise NotFound("Chapter video not found.")
        video = ChapterVideo.objects.only('id', 'report_count').get(id=video_id)
        return Response({'id': video.id, 'report_count': video.report_count}, status=status.HTTP_200_OK)

