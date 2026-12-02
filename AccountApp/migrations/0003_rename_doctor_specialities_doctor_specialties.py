from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("AccountApp", "0002_alter_doctor_options_alter_patient_options_and_more"),
    ]

    operations = [
        migrations.RenameField(
            model_name="doctor",
            old_name="specialities",
            new_name="specialties",
        ),
    ]
