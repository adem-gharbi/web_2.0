from django.db import models
from django.core.validators import MinLengthValidator, RegexValidator
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.core.exceptions import ValidationError


# Validators
license_number_validator = RegexValidator(
    regex=r'^\d{6}$',
    message='Le numéro de licence doit contenir exactement 6 chiffres.'
)
national_id_validator = RegexValidator(
    regex=r'^\d{8}$',
    message='Le numéro national doit contenir exactement 8 chiffres.'
)
phone_validator = RegexValidator(
    regex=r'^\d{8}$',
    message='Le numéro de téléphone doit contenir exactement 8 chiffres.'
)


def validate_birth_date(value):
    if value > timezone.localdate():
        raise ValidationError('La date de naissance ne peut pas être dans le futur.')


class User(AbstractUser):
    """Utilisateur de base du projet."""
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6), license_number_validator],
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    specialties = models.ManyToManyField(
        Specialty, related_name='doctors', blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Médecin'
        verbose_name_plural = 'Médecins'

    def __str__(self):
        return f'Dr. {self.username}'


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[MinLengthValidator(8), national_id_validator],
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'

    def __str__(self):
        return self.username
