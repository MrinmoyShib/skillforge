"""
Output presentation serializers for problems, test cases, and taxonomies.
"""
from rest_framework import serializers


class ChapterSummaryOutputSerializer(serializers.Serializer):
    slug = serializers.CharField()
    title = serializers.CharField()
    stage = serializers.CharField()
    order = serializers.IntegerField()


class ChapterProgressOutputSerializer(serializers.Serializer):
    slug = serializers.CharField()
    title = serializers.CharField()
    stage = serializers.CharField()
    order = serializers.IntegerField()
    summary = serializers.CharField(allow_blank=True)
    total = serializers.IntegerField()
    first_problem_slug = serializers.CharField(allow_null=True)
    solved = serializers.IntegerField(allow_null=True)
    first_unsolved_problem_slug = serializers.CharField(allow_null=True)


class ProblemSiblingOutputSerializer(serializers.Serializer):
    slug = serializers.CharField()
    language = serializers.CharField()
    track_slug = serializers.CharField(allow_blank=True)
    track_name = serializers.CharField(allow_blank=True)


class ChapterVideoOutputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    channel_name = serializers.CharField(allow_blank=True)
    watch_url = serializers.CharField()
    start_seconds = serializers.IntegerField()
    end_seconds = serializers.IntegerField(allow_null=True)
    language = serializers.CharField(allow_blank=True)


class CategoryOutputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    slug = serializers.CharField()
    description = serializers.CharField(allow_blank=True)
    display_order = serializers.IntegerField()
    problem_count = serializers.IntegerField(default=0, required=False)


class TagOutputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    slug = serializers.CharField()


class SampleTestCaseOutputSerializer(serializers.Serializer):
    """
    Public test case serializer — strictly exposes only sample cases.
    """
    id = serializers.IntegerField()
    input_data = serializers.CharField(allow_blank=True)
    expected_output = serializers.CharField()
    is_sample = serializers.BooleanField()
    order = serializers.IntegerField()


class AdminTestCaseOutputSerializer(serializers.Serializer):
    """
    Admin-only test case serializer — includes hidden test cases.
    """
    id = serializers.IntegerField()
    problem_id = serializers.IntegerField()
    input_data = serializers.CharField(allow_blank=True)
    expected_output = serializers.CharField()
    is_sample = serializers.BooleanField()
    order = serializers.IntegerField()
    created_at = serializers.DateTimeField()


class ProblemListOutputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    slug = serializers.CharField()
    base_slug = serializers.CharField(allow_blank=True)
    display_order = serializers.IntegerField()
    chapter = ChapterSummaryOutputSerializer(allow_null=True, required=False)
    language = serializers.CharField(default='cpp')
    difficulty = serializers.CharField()
    challenge_level = serializers.IntegerField()
    xp_reward = serializers.IntegerField()
    category = CategoryOutputSerializer()
    tags = TagOutputSerializer(many=True)
    is_published = serializers.BooleanField()
    created_at = serializers.DateTimeField()


class ProblemDetailOutputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    slug = serializers.CharField()
    base_slug = serializers.CharField(allow_blank=True)
    display_order = serializers.IntegerField()
    chapter = ChapterSummaryOutputSerializer(allow_null=True, required=False)
    description = serializers.CharField()
    difficulty = serializers.CharField()
    challenge_level = serializers.IntegerField()
    xp_reward = serializers.IntegerField()
    category = CategoryOutputSerializer()
    tags = TagOutputSerializer(many=True)
    constraints = serializers.CharField()
    input_format = serializers.CharField()
    output_format = serializers.CharField()
    examples = serializers.ListField()
    starter_code = serializers.CharField()
    language = serializers.CharField()
    time_limit_seconds = serializers.FloatField()
    memory_limit_kb = serializers.IntegerField()
    sample_test_cases = SampleTestCaseOutputSerializer(many=True)
    prev_problem_slug = serializers.CharField(allow_null=True, required=False, default=None)
    next_problem_slug = serializers.CharField(allow_null=True, required=False, default=None)
    siblings = ProblemSiblingOutputSerializer(many=True, required=False, default=list)
    help_videos = ChapterVideoOutputSerializer(many=True, required=False, default=list)
    created_at = serializers.DateTimeField()


class AdminProblemDetailOutputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    slug = serializers.CharField()
    base_slug = serializers.CharField(allow_blank=True)
    display_order = serializers.IntegerField()
    chapter = ChapterSummaryOutputSerializer(allow_null=True, required=False)
    description = serializers.CharField()
    difficulty = serializers.CharField()
    challenge_level = serializers.IntegerField()
    xp_reward = serializers.IntegerField()
    category = CategoryOutputSerializer()
    tags = TagOutputSerializer(many=True)
    constraints = serializers.CharField()
    input_format = serializers.CharField()
    output_format = serializers.CharField()
    examples = serializers.ListField()
    starter_code = serializers.CharField()
    language = serializers.CharField()
    time_limit_seconds = serializers.FloatField()
    memory_limit_kb = serializers.IntegerField()
    is_published = serializers.BooleanField()
    test_cases = serializers.SerializerMethodField()
    created_at = serializers.DateTimeField()
    updated_at = serializers.DateTimeField()

    def get_test_cases(self, obj):
        test_cases = getattr(obj, 'test_cases_list', None)
        if test_cases is None:
            test_cases = obj.test_cases.all()
        return AdminTestCaseOutputSerializer(test_cases, many=True).data
