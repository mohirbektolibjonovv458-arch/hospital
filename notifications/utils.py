"""Bildirishnoma yuborish uchun yordamchi funksiyalar.

send_sms() va send_telegram_message() haqiqiy SMS/Telegram API bilan ishlash uchun
settings.py dagi SMS_API_KEY / TELEGRAM_BOT_TOKEN sozlamalaridan foydalanadi.
Standart holatda (token/kalit kiritilmagan bo'lsa) faqat ichki (in-app) bildirishnoma yaratiladi.
"""
from django.conf import settings


def notify_user(user, message):
    from .models import Notification
    if user is None:
        return
    Notification.objects.create(user=user, message=message)
    if user.telegram_chat_id and settings.TELEGRAM_BOT_TOKEN:
        send_telegram_message(user.telegram_chat_id, message)


def notify_role(role, message):
    from accounts.models import User
    from .models import Notification
    users = User.objects.filter(role=role, is_active=True)
    Notification.objects.bulk_create([Notification(user=u, message=message) for u in users])


def send_telegram_message(chat_id, text):
    """Telegram Bot API orqali xabar yuborish (token sozlangan bo'lsa)."""
    import urllib.request
    import urllib.parse
    if not settings.TELEGRAM_BOT_TOKEN:
        return False
    url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({'chat_id': chat_id, 'text': text}).encode()
    try:
        urllib.request.urlopen(url, data=data, timeout=5)
        return True
    except Exception:
        return False


def send_sms(phone, text):
    """SMS provayder API orqali xabar yuborish (SMS_API_URL / SMS_API_KEY sozlangan bo'lsa)."""
    import urllib.request
    if not settings.SMS_API_KEY or not settings.SMS_API_URL:
        return False
    try:
        req = urllib.request.Request(
            settings.SMS_API_URL,
            data=f"key={settings.SMS_API_KEY}&phone={phone}&text={text}".encode(),
            method='POST',
        )
        urllib.request.urlopen(req, timeout=5)
        return True
    except Exception:
        return False
