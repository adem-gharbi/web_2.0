from rest_framework import serializers

from .models import Doctor, Patient, Specialty, User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'first_name', 'last_name', 'email')


class SpecialtySerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialty
        fields = ('id', 'name')


class DoctorSerializer(serializers.ModelSerializer):
    specialties = SpecialtySerializer(many=True, read_only=True)

    class Meta:
        model = Doctor
        fields = (
            'id', 'username', 'first_name', 'last_name', 'email',
            'license_number', 'phone', 'specialties',
        )


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = (
            'id', 'username', 'first_name', 'last_name', 'email',
            'national_id', 'phone', 'birth_date',
        )
