from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Count
from django.utils import timezone
import datetime

from patients.models import Patient
from appointments.models import Appointment
from departments.models import Department
from doctors.models import Doctor
from accounts.models import User


@login_required
def reports_dashboard(request):
    today = timezone.localdate()
    week_ago = today - datetime.timedelta(days=7)
    month_ago = today - datetime.timedelta(days=30)

    daily_count = Patient.objects.filter(created_at__date=today).count()
    weekly_count = Patient.objects.filter(created_at__date__gte=week_ago).count()
    monthly_count = Patient.objects.filter(created_at__date__gte=month_ago).count()

    top_departments = (Appointment.objects.exclude(department=None)
                        .values('department__name')
                        .annotate(total=Count('id')).order_by('-total')[:5])

    busiest_doctors = (Appointment.objects.exclude(doctor=None)
                        .values('doctor__full_name')
                        .annotate(total=Count('id')).order_by('-total')[:5])

    top_registrators = (Patient.objects.exclude(registered_by=None)
                         .values('registered_by__username', 'registered_by__first_name', 'registered_by__last_name')
                         .annotate(total=Count('id')).order_by('-total')[:5])

    context = {
        'daily_count': daily_count,
        'weekly_count': weekly_count,
        'monthly_count': monthly_count,
        'top_departments': top_departments,
        'busiest_doctors': busiest_doctors,
        'top_registrators': top_registrators,
    }
    return render(request, 'reports/reports_dashboard.html', context)
