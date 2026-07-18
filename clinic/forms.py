from django import forms
from .models import Bemor


class BemorForm(forms.ModelForm):
    class Meta:
        model = Bemor
        fields = ["ism", "familiya", "telefon", "yosh", "shikoyat"]
        widgets = {
            "ism": forms.TextInput(attrs={"class": "input", "placeholder": "Ismingiz"}),
            "familiya": forms.TextInput(attrs={"class": "input", "placeholder": "Familiyangiz"}),
            "telefon": forms.TextInput(attrs={"class": "input", "placeholder": "+998 90 123 45 67"}),
            "yosh": forms.NumberInput(attrs={"class": "input", "placeholder": "Yoshingiz"}),
            "shikoyat": forms.Textarea(
                attrs={"class": "input", "rows": 4, "placeholder": "Nima sizni bezovta qilmoqda? (masalan: tish og'rig'i, bosh og'rig'i...)"}
            ),
        }
