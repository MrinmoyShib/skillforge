from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User, UserProfile


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Profile'


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)
    list_display = ('username', 'email', 'is_staff', 'is_active', 'pending_email_verification', 'date_joined')

    def save_model(self, request, obj, form, change):
        if change and 'is_active' in form.changed_data:
            obj.pending_email_verification = False
            if obj.is_active and obj.email_verified_at is None:
                from django.utils import timezone
                obj.email_verified_at = timezone.now()
        super().save_model(request, obj, form, change)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_xp', 'current_level', 'problems_solved_count', 'current_streak_days')
    search_fields = ('user__username', 'display_name')

