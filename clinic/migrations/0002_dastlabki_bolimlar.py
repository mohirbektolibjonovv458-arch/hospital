from django.db import migrations


def bolimlarni_qoshish(apps, schema_editor):
    Bolim = apps.get_model("clinic", "Bolim")
    bolimlar = [
        {"nomi": "Terapiya", "xona_raqami": "101", "kalit_sozlar": "isitma, sovuq qotish, gripp, tomoq og'rig'i, umumiy holsizlik"},
        {"nomi": "Stomatologiya", "xona_raqami": "102", "kalit_sozlar": "tish, milk, tish og'rig'i"},
        {"nomi": "LOR", "xona_raqami": "103", "kalit_sozlar": "burun, quloq, eshitish, tomoq"},
        {"nomi": "Nevrologiya", "xona_raqami": "104", "kalit_sozlar": "bosh og'rig'i, bosh aylanishi, uyqusizlik"},
        {"nomi": "Xirurgiya", "xona_raqami": "105", "kalit_sozlar": "jarohat, yara, singan, kesilgan"},
        {"nomi": "Umumiy qabul", "xona_raqami": "100", "kalit_sozlar": ""},
    ]
    for b in bolimlar:
        Bolim.objects.get_or_create(nomi=b["nomi"], defaults=b)


def bolimlarni_ochirish(apps, schema_editor):
    Bolim = apps.get_model("clinic", "Bolim")
    Bolim.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ("clinic", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(bolimlarni_qoshish, bolimlarni_ochirish),
    ]
