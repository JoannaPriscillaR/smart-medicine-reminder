from django import forms
from .models import Medicine

class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ['name', 'dosage', 'time_to_take', 'notes']
        widgets = {
            'time_to_take': forms.TimeInput(attrs={'type': 'time'}),
        }