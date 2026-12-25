"""Add certification and projects fields to Course."""
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("api", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="course",
            name="certification",
            field=models.CharField(blank=True, default="", max_length=300),
        ),
        migrations.AddField(
            model_name="course",
            name="projects",
            field=models.JSONField(blank=True, default=list),
        ),
    ]