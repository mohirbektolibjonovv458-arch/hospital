from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Bolim",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nomi", models.CharField(max_length=100, verbose_name="Bo'lim nomi")),
                ("xona_raqami", models.CharField(max_length=20, verbose_name="Xona raqami")),
                ("kalit_sozlar", models.CharField(blank=True, help_text="Masalan: tish, milk, og'riq — shikoyatda shu so'zlar bo'lsa shu bo'limga yo'naltiriladi", max_length=255, verbose_name="Kalit so'zlar (vergul bilan)")),
            ],
            options={
                "verbose_name": "Bo'lim",
                "verbose_name_plural": "Bo'limlar",
            },
        ),
        migrations.CreateModel(
            name="Bemor",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("ism", models.CharField(max_length=50, verbose_name="Ismi")),
                ("familiya", models.CharField(max_length=50, verbose_name="Familiyasi")),
                ("telefon", models.CharField(max_length=20, verbose_name="Telefon raqami")),
                ("yosh", models.PositiveIntegerField(verbose_name="Yoshi")),
                ("shikoyat", models.TextField(verbose_name="Shikoyat / kasallik haqida")),
                ("holat", models.CharField(choices=[("kutmoqda", "Navbatda kutmoqda"), ("qabulda", "Qabul qilindi"), ("tugadi", "Qabul tugadi")], default="kutmoqda", max_length=20, verbose_name="Holati")),
                ("yaratilgan_sana", models.DateTimeField(auto_now_add=True, verbose_name="Ro'yxatga olingan vaqt")),
                ("bolim", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="clinic.bolim", verbose_name="Yo'naltirilgan bo'lim")),
            ],
            options={
                "verbose_name": "Bemor",
                "verbose_name_plural": "Bemorlar",
                "ordering": ["-yaratilgan_sana"],
            },
        ),
    ]
