from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from appointments.models import Appointment


@login_required
def queue_board(request):
    """Kutayotgan bemorlar ro'yxati (navbat taxtasi)."""
    waiting = Appointment.objects.select_related('patient', 'doctor', 'department').filter(
        status=Appointment.Status.WAITING).order_by('patient__queue_number')
    with_doctor = Appointment.objects.select_related('patient', 'doctor', 'department').filter(
        status=Appointment.Status.WITH_DOCTOR).order_by('patient__queue_number')
    return render(request, 'queues/queue_board.html', {'waiting': waiting, 'with_doctor': with_doctor})


@login_required
def call_next_status(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    appointment.status = Appointment.Status.WITH_DOCTOR
    appointment.save()
    messages.success(request, f"#{appointment.patient.queue_number} - {appointment.patient.full_name} chaqirildi.")
    return redirect('queues:board')


@login_required
def mark_completed(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    appointment.status = Appointment.Status.COMPLETED
    if appointment.room:
        appointment.room.status = appointment.room.Status.FREE
        appointment.room.save()
    appointment.save()
    messages.success(request, "Navbat yakunlandi (Completed).")
    return redirect('queues:board')
