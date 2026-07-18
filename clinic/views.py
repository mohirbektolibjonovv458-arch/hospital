from django.shortcuts import render, redirect, get_object_or_404
from .models import Bemor, Bolim
from .forms import BemorForm


def bolim_topish(shikoyat_matni):
    """Shikoyat matnidagi kalit so'zlarga qarab mos bo'limni topadi."""
    matn = shikoyat_matni.lower()
    for bolim in Bolim.objects.all():
        sozlar = [s.strip().lower() for s in bolim.kalit_sozlar.split(",") if s.strip()]
        for soz in sozlar:
            if soz in matn:
                return bolim
    # Hech narsa topilmasa, "Umumiy qabul" bo'limini qaytaradi (bo'lsa)
    return Bolim.objects.filter(nomi__iexact="Umumiy qabul").first()


def royhatga_olish(request):
    """Bemorni ro'yxatga olish sahifasi."""
    if request.method == "POST":
        form = BemorForm(request.POST)
        if form.is_valid():
            bemor = form.save(commit=False)
            bemor.bolim = bolim_topish(bemor.shikoyat)
            bemor.save()
            return redirect("natija", bemor_id=bemor.id)
    else:
        form = BemorForm()
    return render(request, "clinic/royhat.html", {"form": form})


def natija(request, bemor_id):
    """Bemorga qaysi bo'limga borishi kerakligini ko'rsatadi."""
    bemor = get_object_or_404(Bemor, id=bemor_id)
    return render(request, "clinic/natija.html", {"bemor": bemor})


def bemorlar_royhati(request):
    """Qabulxona/admin uchun barcha bemorlar ro'yxati."""
    bemorlar = Bemor.objects.all()
    return render(request, "clinic/royhat_list.html", {"bemorlar": bemorlar})


def holatni_ozgartir(request, bemor_id):
    """Bemor holatini navbat bo'yicha o'zgartirish (kutmoqda -> qabulda -> tugadi)."""
    bemor = get_object_or_404(Bemor, id=bemor_id)
    tartib = ["kutmoqda", "qabulda", "tugadi"]
    joriy_index = tartib.index(bemor.holat)
    if joriy_index < len(tartib) - 1:
        bemor.holat = tartib[joriy_index + 1]
        bemor.save()
    return redirect("bemorlar_royhati")
