from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.admin import AppointmentInline

from .models import Doctor, Patient, Specialty, User


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations', {'fields': ('first_name', 'last_name', 'email')}),
    )


class AccountAdminMixin:
    """Crée les comptes Médecin/Patient sans mot de passe utilisable."""

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_unusable_password()
        super().save_model(request, obj, form, change)


@admin.register(Doctor)
class DoctorAdmin(AccountAdminMixin, admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'license_number', 'phone')
    list_filter = ('specialties',)
    search_fields = ('license_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'email', 'first_name', 'last_name')}),
        ('Médecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )
    filter_horizontal = ('specialties',)

    def get_readonly_fields(self, request, obj=None):
        return ('license_number',) if obj else ()


@admin.register(Patient)
class PatientAdmin(AccountAdminMixin, admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'email', 'first_name', 'last_name')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    inlines = (AppointmentInline,)

    def get_readonly_fields(self, request, obj=None):
        return ('national_id',) if obj else ()
