from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone
from datetime import timedelta

from AccountApp.models import Doctor, Patient
from .models import Appointment


class AppointmentTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create_user(
            username='doctor_test',
            password='secret123',
            license_number='123456',
            phone='22123456',
        )
        self.patient = Patient.objects.create_user(
            username='patient_test',
            password='secret123',
            national_id='12345678',
            phone='22123456',
            birth_date=timezone.localdate() - timedelta(days=3650),
        )

    def test_future_appointment_is_valid(self):
        appointment = Appointment(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() + timedelta(days=1),
            reason='Consultation',
        )
        appointment.full_clean()
        appointment.save()
        self.assertEqual(appointment.status, Appointment.Status.PENDING)

    def test_past_appointment_is_rejected_on_creation(self):
        appointment = Appointment(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() - timedelta(days=1),
            reason='Consultation',
        )
        with self.assertRaises(ValidationError):
            appointment.full_clean()
