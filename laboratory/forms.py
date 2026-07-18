from django import forms
from .models import LabTest


class LabTestOrderForm(forms.ModelForm):
    class Meta:
        model = LabTest
        fields = ['test_type']
        widgets = {'test_type': forms.Select(attrs={'class': 'form-select'})}


class LabResultForm(forms.ModelForm):
    class Meta:
        model = LabTest
        fields = ['status', 'result', 'result_file']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
            'result': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'result_file': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
