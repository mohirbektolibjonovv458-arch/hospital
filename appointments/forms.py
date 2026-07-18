from django import forms
from .models import Appointment
from doctors.models import Doctor
from rooms.models import Room


class RouteAppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['department', 'doctor', 'room', 'status']
        widgets = {
            'department': forms.Select(attrs={'class': 'form-select', 'id': 'id_department'}),
            'doctor': forms.Select(attrs={'class': 'form-select', 'id': 'id_doctor'}),
            'room': forms.Select(attrs={'class': 'form-select', 'id': 'id_room'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class DoctorExaminationForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['diagnosis', 'exam_result', 'recommendation', 'prescription', 'next_appointment_date', 'status']
        widgets = {
            'diagnosis': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'exam_result': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'recommendation': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'prescription': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'next_appointment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
