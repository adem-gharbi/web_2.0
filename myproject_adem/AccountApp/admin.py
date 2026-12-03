from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.admin import AppointmentInline

from .models import Doctor, Patient, Specialty, User
from django.contrib.auth.admin import UserAdmin


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)
@admin.register(User)    

class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('information', {'fields': ('first_name', 'last_name', 'email')}),
    )
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1
    readonly_fields = ('created_at', 'updated_at')    


class DoctorPersoclass(admin.ModelAdmin):
    inlines = [AppointmentInline]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_unusable_password()
        super().save_model(request, obj, form, change)     


class AccountAdminMixin:
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_unusable_password()
        super().save_model(request, obj, form, change)


@admin.register(Doctor,DoctorPersoclass)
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
class patientPersoclass(admin.ModelAdmin):
    inlines = [AppointmentInline]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_unusable_password()
        super().save_model(request, obj, form, change)


@admin.register(Patient,patientPersoclass)
class PatientAdmin(AccountAdminMixin, admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'email', 'first_name', 'last_name')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    inlines = (AppointmentInline,)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('first_name', 'last_name', 'email')}),
    )
