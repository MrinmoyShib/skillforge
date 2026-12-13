from django.contrib import admin

from .models import ActivityLog, LevelRequirement, StaffXPAuditLog, UserProgress


@admin.register(LevelRequirement)
class LevelRequirementAdmin(admin.ModelAdmin):
    list_display = ('level', 'title', 'xp_threshold')
    ordering = ('level',)


@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'problem', 'solved', 'xp_awarded', 'first_solved_at')
    list_filter = ('solved', 'first_solved_at')
    search_fields = ('user__username', 'problem__title')
    ordering = ('-first_solved_at',)


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity_type', 'is_public', 'description', 'created_at')
    list_filter = ('activity_type', 'is_public', 'created_at')
    search_fields = ('user__username', 'description')
    ordering = ('-created_at',)


@admin.register(StaffXPAuditLog)
class StaffXPAuditLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'adjusted_by', 'xp_delta', 'applied_delta', 'new_xp', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'adjusted_by__username', 'reason')
    ordering = ('-created_at',)

