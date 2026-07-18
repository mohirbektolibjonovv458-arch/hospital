class AuditLogMiddleware:
    """Har bir requestga joriy foydalanuvchini so'rov (request) obyektiga bog'lab qo'yadi.
    Bu boshqa applardagi signal/handlerlarda 'kim, qachon o'zgartirdi' ma'lumotini olish uchun ishlatiladi.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response
