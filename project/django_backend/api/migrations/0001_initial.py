"""Initial migration for api app.

Generated from api/models.py. If you change models, run:
    python manage.py makemigrations api
"""
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Course",
            fields=[
                ("id", models.BigAutoField(primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=200, unique=True)),
                ("category", models.CharField(
                    max_length=20,
                    choices=[
                        ("programming", "Programming"),
                        ("web", "Web Development"),
                        ("networking", "Networking"),
                        ("security", "Cybersecurity"),
                        ("design", "Graphics/Design"),
                        ("office", "Office/Freelancing"),
                    ],
                )),
                ("icon", models.CharField(default="fa-solid fa-book", max_length=100)),
                ("duration", models.CharField(max_length=50)),
                ("level", models.CharField(
                    max_length=20,
                    choices=[
                        ("beginner", "Beginner"),
                        ("intermediate", "Intermediate"),
                        ("advanced", "Advanced"),
                        ("mixed", "Beginner→Advanced"),
                    ],
                )),
                ("fee", models.CharField(max_length=50)),
                ("mode", models.CharField(
                    default="both", max_length=20,
                    choices=[("onsite", "Onsite"), ("online", "Online"), ("both", "Onsite/Online")],
                )),
                ("instructor", models.CharField(max_length=100)),
                ("syllabus", models.JSONField(blank=True, default=list)),
                ("requirements", models.JSONField(blank=True, default=list)),
                ("is_active", models.BooleanField(default=True)),
            ],
            options={"ordering": ["title"]},
        ),
        migrations.CreateModel(
            name="Certification",
            fields=[
                ("id", models.BigAutoField(primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("name", models.CharField(max_length=200)),
                ("provider", models.CharField(max_length=100)),
                ("fee", models.CharField(max_length=50)),
                ("mode", models.CharField(default="Online", max_length=50)),
            ],
            options={"ordering": ["provider", "name"]},
        ),
        migrations.CreateModel(
            name="ScheduleItem",
            fields=[
                ("id", models.BigAutoField(primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("day", models.CharField(
                    max_length=3,
                    choices=[("Mon", "Mon"), ("Tue", "Tue"), ("Wed", "Wed"),
                             ("Thu", "Thu"), ("Fri", "Fri"), ("Sat", "Sat")],
                )),
                ("time", models.CharField(max_length=50)),
                ("course", models.CharField(max_length=200)),
                ("instructor", models.CharField(max_length=100)),
                ("room", models.CharField(max_length=50)),
                ("batch", models.CharField(
                    max_length=10,
                    choices=[("morning", "Morning"), ("evening", "Evening")],
                )),
                ("program", models.CharField(
                    max_length=10,
                    choices=[("regular", "Regular"), ("government", "Government")],
                )),
                ("status", models.CharField(
                    default="open", max_length=10,
                    choices=[("running", "Running"), ("upcoming", "Upcoming"), ("open", "Admissions Open")],
                )),
                ("start_date", models.DateField(blank=True, null=True)),
            ],
            options={"ordering": ["day", "time"]},
        ),
        migrations.CreateModel(
            name="Instructor",
            fields=[
                ("id", models.BigAutoField(primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("name", models.CharField(max_length=100)),
                ("role", models.CharField(max_length=100)),
                ("certs", models.JSONField(blank=True, default=list)),
                ("img", models.URLField()),
                ("linkedin", models.URLField(blank=True)),
                ("twitter", models.URLField(blank=True)),
                ("email", models.EmailField(blank=True, max_length=254)),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="Testimonial",
            fields=[
                ("id", models.BigAutoField(primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("quote", models.TextField()),
                ("author", models.CharField(max_length=100)),
                ("course", models.CharField(max_length=100)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="GalleryImage",
            fields=[
                ("id", models.BigAutoField(primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("src", models.URLField()),
                ("caption", models.CharField(blank=True, max_length=200)),
                ("order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["order", "id"]},
        ),
        migrations.CreateModel(
            name="AdmissionInquiry",
            fields=[
                ("id", models.BigAutoField(primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("name", models.CharField(max_length=100)),
                ("phone", models.CharField(max_length=30)),
                ("email", models.EmailField(max_length=254)),
                ("course", models.CharField(max_length=200)),
                ("program", models.CharField(
                    max_length=10,
                    choices=[("regular", "Regular"), ("navttc", "NAVTTC (Government)"), ("huawei", "Huawei ICT Academy")],
                )),
                ("message", models.TextField(blank=True)),
                ("status", models.CharField(
                    default="new", max_length=10,
                    choices=[("new", "New"), ("contacted", "Contacted"), ("enrolled", "Enrolled"), ("rejected", "Rejected")],
                )),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="NewsletterSubscriber",
            fields=[
                ("id", models.BigAutoField(primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("email", models.EmailField(max_length=254, unique=True)),
            ],
        ),
    ]