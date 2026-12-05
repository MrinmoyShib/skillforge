"""
Utility functions for the core app and project wide usages.
"""
from django.utils.text import slugify


def generate_unique_slug(instance, text: str, slug_field: str = 'slug', default: str = 'item') -> str:
    """
    Generates a unique slug for a model instance, ensuring no collision with existing records.
    """
    base_slug = slugify(text) or default
    slug = base_slug
    counter = 1
    model_class = instance.__class__

    qs = model_class.objects.all()
    if instance.pk:
        qs = qs.exclude(pk=instance.pk)

    while qs.filter(**{slug_field: slug}).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1

    return slug
