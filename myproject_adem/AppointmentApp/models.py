from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.urls import reverse
from AccountApp.models import Doctor, Patient


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'En attente'
        CONFIRMED = 'confirmed', 'Confirmé'
        CANCELLED = 'cancelled', 'Annulé'

    reason = models.TextField()
    prescription = models.FileField(
        blank=True,
        upload_to='prescriptions/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE, related_name='appointments'
    )
    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE, related_name='appointments'
    )

    def clean(self):
        super().clean()
        if self.appointment_date and self.appointment_date < timezone.now():
            if self.pk:
                original_date = (
                    type(self).objects.using(self._state.db)
                    .filter(pk=self.pk)
                    .values_list('appointment_date', flat=True)
                    .first()
                )
                if original_date == self.appointment_date:
                    return
            raise ValidationError({
                'appointment_date': (
                    'La date du rendez-vous ne peut pas être dans le passé.'
                )
            })

    class Meta:
        ordering = ['appointment_date']
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date',
                violation_error_message=(
                    'Ce médecin a déjà un rendez-vous à cette date.'
                ),
            )
        ]

    def __str__(self):
        return f'{self.patient} - {self.doctor} - {self.appointment_date}'

    def get_absolute_url(self):
        return reverse('mes_rdv', kwargs={'patient_id': self.patient_id})
