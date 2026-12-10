from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.utils import timezone

from .models import Patient


def _configure_patient_inputs(form):
    form.fields['national_id'].label = 'Numéro CIN'
    form.fields['national_id'].help_text = 'Saisissez exactement 8 chiffres.'
    form.fields['national_id'].widget.attrs.update({
        'inputmode': 'numeric',
        'pattern': '[0-9]{8}',
        'minlength': '8',
        'maxlength': '8',
        'title': 'Le numéro CIN doit contenir exactement 8 chiffres.',
    })

    form.fields['phone'].label = 'Téléphone'
    form.fields['phone'].help_text = 'Saisissez exactement 8 chiffres, sans espaces.'
    form.fields['phone'].widget.attrs.update({
        'inputmode': 'numeric',
        'pattern': '[0-9]{8}',
        'minlength': '8',
        'maxlength': '8',
        'autocomplete': 'tel',
        'title': 'Le numéro de téléphone doit contenir exactement 8 chiffres.',
    })

    form.fields['birth_date'].label = 'Date de naissance'
    form.fields['birth_date'].help_text = 'La date ne peut pas être dans le futur.'
    form.fields['birth_date'].widget.attrs['max'] = timezone.localdate().isoformat()


class PatientCreateForm(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _configure_patient_inputs(self)

    class Meta(UserCreationForm.Meta):
        model = Patient
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'national_id',
            'phone',
            'birth_date',
        )
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }


class PatientUpdateForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _configure_patient_inputs(self)

    class Meta:
        model = Patient
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'national_id',
            'phone',
            'birth_date',
        )
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }
