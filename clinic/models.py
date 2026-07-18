from django.db import models


class Bolim(models.Model):
    """Kasalxona bo'limi (masalan: Terapiya, Stomatologiya, LOR)."""

    nomi = models.CharField("Bo'lim nomi", max_length=100)
    xona_raqami = models.CharField("Xona raqami", max_length=20)
    kalit_sozlar = models.CharField(
        "Kalit so'zlar (vergul bilan)",
        max_length=255,
        blank=True,
        help_text="Masalan: tish, milk, og'riq — shikoyatda shu so'zlar bo'lsa shu bo'limga yo'naltiriladi",
    )

    class Meta:
        verbose_name = "Bo'lim"
        verbose_name_plural = "Bo'limlar"

    def __str__(self):
        return f"{self.nomi} ({self.xona_raqami}-xona)"


class Bemor(models.Model):
    """Kasalxonaga kelgan bemor."""

    HOLAT_TANLOVLARI = [
        ("kutmoqda", "Navbatda kutmoqda"),
        ("qabulda", "Qabul qilindi"),
        ("tugadi", "Qabul tugadi"),
    ]

    ism = models.CharField("Ismi", max_length=50)
    familiya = models.CharField("Familiyasi", max_length=50)
    telefon = models.CharField("Telefon raqami", max_length=20)
    yosh = models.PositiveIntegerField("Yoshi")
    shikoyat = models.TextField("Shikoyat / kasallik haqida")
    bolim = models.ForeignKey(
        Bolim, verbose_name="Yo'naltirilgan bo'lim", on_delete=models.SET_NULL, null=True, blank=True
    )
    holat = models.CharField("Holati", max_length=20, choices=HOLAT_TANLOVLARI, default="kutmoqda")
    yaratilgan_sana = models.DateTimeField("Ro'yxatga olingan vaqt", auto_now_add=True)

    class Meta:
        verbose_name = "Bemor"
        verbose_name_plural = "Bemorlar"
        ordering = ["-yaratilgan_sana"]

    def __str__(self):
        return f"{self.ism} {self.familiya}"
