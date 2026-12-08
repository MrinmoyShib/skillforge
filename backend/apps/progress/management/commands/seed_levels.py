"""
Seed command to populate initial LevelRequirement progression thresholds.
"""
from django.core.management.base import BaseCommand
from django.db import transaction

from apps.progress.models import LevelRequirement
from apps.progress.services.leveling import DEFAULT_LEVELS

TIERS = [
    {"level": lvl, "xp_threshold": xp, "title": title}
    for lvl, xp, title in DEFAULT_LEVELS
]


class Command(BaseCommand):
    help = "Seeds LevelRequirement tiers into the database."

    def handle(self, *args, **options):
        self.stdout.write("Seeding level requirements...")
        created_count = 0
        updated_count = 0

        # Update descending so moving an existing threshold (e.g. 1750) down a level
        # does not collide with the unique xp_threshold constraint mid-loop.
        with transaction.atomic():
            for tier in reversed(TIERS):
                obj, created = LevelRequirement.objects.update_or_create(
                    level=tier["level"],
                    defaults={
                        "xp_threshold": tier["xp_threshold"],
                        "title": tier["title"],
                    }
                )
                if created:
                    created_count += 1
                else:
                    updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully seeded level requirements ({created_count} created, {updated_count} updated)."
            )
        )

