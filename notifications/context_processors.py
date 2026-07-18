def unread_notifications(request):
    if request.user.is_authenticated:
        qs = request.user.notifications.filter(is_read=False)
        return {'unread_notifications': qs[:10], 'unread_count': qs.count()}
    return {'unread_notifications': [], 'unread_count': 0}
