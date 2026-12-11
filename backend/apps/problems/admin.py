from django.contrib import admin

from .models import Category, Chapter, ChapterVideo, Problem, Tag, TestCase


@admin.register(Chapter)
class ChapterAdmin(admin.ModelAdmin):
    list_display = ('order', 'title', 'slug', 'stage', 'challenge_level')
    list_filter = ('stage', 'challenge_level')
    search_fields = ('title', 'slug', 'summary')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('order', 'id')


@admin.register(ChapterVideo)
class ChapterVideoAdmin(admin.ModelAdmin):
    list_display = (
        'chapter',
        'language',
        'title',
        'channel_name',
        'is_active',
        'report_count',
        'start_seconds',
        'order',
    )
    list_select_related = ('chapter',)
    list_filter = ('language', 'is_active', 'chapter')
    search_fields = ('title', 'channel_name', 'youtube_id', 'chapter__title', 'chapter__slug')
    ordering = ('chapter__order', 'language', 'order', 'id')


class TestCaseInline(admin.TabularInline):
    model = TestCase
    extra = 1
    fields = ('order', 'is_sample', 'input_data', 'expected_output')


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'language',
        'difficulty',
        'challenge_level',
        'chapter',
        'display_order',
        'base_slug',
        'category',
        'xp_reward',
        'is_published',
        'created_at',
    )
    list_select_related = ('category', 'chapter')
    list_filter = ('language', 'difficulty', 'challenge_level', 'chapter', 'category', 'is_published')
    search_fields = ('title', 'description', 'slug', 'base_slug')
    ordering = ('display_order', 'id')
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('tags',)
    inlines = [TestCaseInline]
    actions = ['publish_selected', 'unpublish_selected']

    @admin.action(description="Publish selected problems")
    def publish_selected(self, request, queryset):
        queryset.update(is_published=True)

    @admin.action(description="Unpublish selected problems")
    def unpublish_selected(self, request, queryset):
        queryset.update(is_published=False)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'display_order')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(TestCase)
class TestCaseAdmin(admin.ModelAdmin):
    list_display = ('id', 'problem', 'is_sample', 'order')
    list_select_related = ('problem',)
    list_filter = ('is_sample', 'problem')

