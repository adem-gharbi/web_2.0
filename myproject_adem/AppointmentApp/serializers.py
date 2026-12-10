from rest_framework import serializers

from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = (
            'id', 'doctor', 'patient', 'reason', 'prescription',
            'status', 'duration_minutes', 'appointment_date',
            'created_at', 'updated_at',
        )
        read_only_fields = ('created_at', 'updated_at')
