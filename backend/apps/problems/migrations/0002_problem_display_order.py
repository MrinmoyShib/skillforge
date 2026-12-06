# Generated manually to match Django makemigrations problems -n problem_display_order

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('problems', '0001_initial'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='problem',
            options={'ordering': ['challenge_level', 'category__display_order', 'display_order', 'id']},
        ),
        migrations.AddField(
            model_name='problem',
            name='display_order',
            field=models.PositiveIntegerField(db_index=True, default=0, help_text='Order within a tier (1 = first)'),
        ),
    ]
