from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'date du rendez-vous'
    parameter_name = 'filter'

    def lookups(self, request, model_admin):
        return [
            ('today', "Aujourd'hui"),
            ('upcoming', 'À venir'),
            ('week', 'Cette semaine'),
        ]

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start, end))
        return queryset


@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.action(description='Annuler les rendez-vous sélectionnés')
def cancel_appointment(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CANCELLED)


class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirm_appointment, cancel_appointment]
    list_display = ('appointment_date', 'doctor', 'patient', 'duration_minutes', 'status')
    list_filter = ('status', 'doctor', DateAppointmentFilter)
    search_fields = (
        'patient__last_name',
        'patient__national_id',
        'doctor__last_name',
        'doctor__license_number',
    )
    ordering = ('-appointment_date',)
    list_per_page = 20
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Participants', {'fields': ('doctor', 'patient')}),
        ('Planification', {
            'fields': ('appointment_date', 'duration_minutes', 'status'),
        }),
        ('Dossier', {'fields': ('reason', 'prescription')}),
        ('Suivi', {'fields': ('created_at', 'updated_at')}),
    )
