"""
Models for Coding Problems, Categories, Tags, and TestCases.
"""
from django.core.validators import RegexValidator
from django.db import models

from apps.core.models import TimeStampedModel
from apps.core.utils import generate_unique_slug


class Category(TimeStampedModel):
    """
    Problem taxonomy category (e.g. Arrays, Strings, Dynamic Programming).
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(self, self.name, default='category')
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Tag(TimeStampedModel):
    """
    Tags for fine-grained problem classification (e.g. two-pointers, sliding-window).
    """
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=60, unique=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(self, self.name, default='tag')
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Chapter(TimeStampedModel):
    """
    Curriculum chapter grouping related challenges across a stage.
    """
    STAGE_BEGINNER = 'beginner'
    STAGE_INTERMEDIATE = 'intermediate'
    STAGE_EXPERT = 'expert'

    STAGE_CHOICES = [
        (STAGE_BEGINNER, 'Beginner'),
        (STAGE_INTERMEDIATE, 'Intermediate'),
        (STAGE_EXPERT, 'Expert'),
    ]

    slug = models.SlugField(max_length=120, unique=True)
    title = models.CharField(max_length=255)
    stage = models.CharField(max_length=20, choices=STAGE_CHOICES, db_index=True)
    order = models.PositiveIntegerField(unique=True, help_text="Curriculum chapter order (1 to 30)")
    summary = models.TextField(blank=True, default='')
    challenge_level = models.PositiveSmallIntegerField(
        default=1,
        help_text="Progression tier from 1 (Beginner) to 5 (Expert)"
    )

    class Meta:
        ordering = ['order', 'id']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(self, self.title, default='chapter')
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.order:02d}. {self.title}"


class Problem(TimeStampedModel):
    """
    Coding challenge definition.
    """
    DIFFICULTY_EASY = 'easy'
    DIFFICULTY_MEDIUM = 'medium'
    DIFFICULTY_HARD = 'hard'

    DIFFICULTY_CHOICES = [
        (DIFFICULTY_EASY, 'Easy'),
        (DIFFICULTY_MEDIUM, 'Medium'),
        (DIFFICULTY_HARD, 'Hard'),
    ]

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, db_index=True)
    base_slug = models.SlugField(
        max_length=255,
        blank=True,
        default='',
        db_index=True,
        help_text="Slug without the language track prefix"
    )
    description = models.TextField(help_text="Full markdown problem description")
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, db_index=True)
    challenge_level = models.PositiveSmallIntegerField(
        default=1,
        help_text="Progression tier from 1 (Beginner) to 5 (Expert)",
        db_index=True
    )
    display_order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        help_text="Curriculum position (1 to 150) within a track"
    )
    chapter = models.ForeignKey(
        Chapter,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='problems'
    )
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='problems')
    tags = models.ManyToManyField(Tag, blank=True, related_name='problems')
    xp_reward = models.PositiveIntegerField(default=50, help_text="XP awarded on first accepted solve")
    
    constraints = models.TextField(blank=True, help_text="Constraints on inputs and bounds")
    input_format = models.TextField(blank=True, help_text="Input stream format specification")
    output_format = models.TextField(blank=True, help_text="Expected output format specification")
    examples = models.JSONField(default=list, blank=True, help_text="List of example inputs, outputs, and explanations")
    
    starter_code = models.TextField(blank=True, help_text="Initial C++ boilerplate provided to the user")
    language = models.CharField(max_length=50, default='cpp', help_text="Target programming language")
    time_limit_seconds = models.FloatField(default=2.0, help_text="Maximum CPU time limit in seconds")
    memory_limit_kb = models.PositiveIntegerField(default=262144, help_text="Memory limit in KB (256 MB)")
    
    is_published = models.BooleanField(default=False, db_index=True)

    class Meta:
        ordering = ['display_order', 'id']
        indexes = [
            models.Index(fields=['difficulty', 'is_published']),
            models.Index(fields=['challenge_level', 'is_published']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(self, self.title, default="problem")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"[{self.get_difficulty_display()}] {self.title}"


class ChapterVideo(TimeStampedModel):
    """
    Curated YouTube tutorial link scoped to a chapter (and optionally a track language).
    """
    LANGUAGE_ALL = ''
    LANGUAGE_PYTHON = 'python'
    LANGUAGE_JAVASCRIPT = 'javascript'
    LANGUAGE_CPP = 'cpp'

    LANGUAGE_CHOICES = [
        (LANGUAGE_ALL, 'All Languages'),
        (LANGUAGE_PYTHON, 'Python'),
        (LANGUAGE_JAVASCRIPT, 'JavaScript'),
        (LANGUAGE_CPP, 'C++'),
    ]

    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name='videos')
    language = models.CharField(
        max_length=20,
        choices=LANGUAGE_CHOICES,
        blank=True,
        default='',
        db_index=True,
    )
    youtube_id = models.CharField(
        max_length=11,
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z0-9_-]{11}$',
                message="YouTube ID must be 11 valid characters.",
            )
        ],
    )
    title = models.CharField(max_length=255)
    channel_name = models.CharField(max_length=255, blank=True, default='')
    start_seconds = models.PositiveIntegerField(default=0)
    end_seconds = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True, db_index=True)
    report_count = models.PositiveIntegerField(default=0)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']
        constraints = [
            models.UniqueConstraint(
                fields=['chapter', 'language', 'youtube_id'],
                name='unique_chapter_language_youtube_id',
            )
        ]

    @property
    def watch_url(self) -> str:
        return f"https://www.youtube.com/watch?v={self.youtube_id}&t={self.start_seconds}s"

    def __str__(self):
        lang = self.language or 'all'
        return f"{self.chapter.slug} [{lang}]: {self.title}"


class TestCase(TimeStampedModel):
    """
    Test cases for evaluating problem submissions.
    Sample cases are visible to learners; hidden cases are used for evaluation only.
    """
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, related_name='test_cases')
    input_data = models.TextField(blank=True, default='', help_text="Standard input provided to the program")
    expected_output = models.TextField(help_text="Exact standard output expected")
    is_sample = models.BooleanField(default=False, help_text="If true, visible on the problem page as an example")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        case_type = "Sample" if self.is_sample else "Hidden"
        return f"{case_type} Case #{self.id} for {self.problem.title}"


TestCase.__test__ = False
