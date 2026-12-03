from django.contrib import admin
from .models import Appointment
from django.utils import timezone

from datetime import timedelta
from django.contrib.auth.admin import UserAdmin

def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status='confirmed')


class DateAppointmentFilter(admin.SimpleListFilter):
    title="date du  "
    parameter_name='filter'
    def lookups(self, request, model_admin):
        return [('today','Today'),('upcoming','Upcoming app',('week','this week'))]
    
    def queryset(self, request, queryset):
        today=timezone.now()
        if self.value()=='today':
            return queryset.filter(Appointment_date ='today')
        if self.value()=='upcoming':
            return queryset.filter(Appointment_date__gt=today)
        if self.value()=='week':
            start='today' - timedelta(days=today.weekday())
            end=start + timedelta(days=6)
            return queryset.filter(Appointment_date__range=(start,end))
            return queryset     

@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status='confirmed')

 
class appointmentAdminPerso(admin.ModelAdmin):
    actions = [confirm_appointment]
    list_display = ("reason", "status", "duration_minutes", "appointment_date")
    list_filter = ("status", "appointment_date", DateAppointmentFilter)
    list_editable = ("status",)
    search_fields = ("reason",)
    ordering = ("appointment_date",)
    list_per_page = 2
    actions = [confirm_appointment]
class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0
    readonly_fields = ('created_at', 'updated_at')


# Register your models here.
# admin.site.register(Appointment)
 
# class AppointmentAdminPers(admin.ModelAdmin):
#     list_display=("reason","status","duration_minutes","appointment_date")
# admin.site.register(Appointment,AppointmentAdminPers)
 
@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    list_display=("reason","status","duration_minutes","appointment_date")
    list_filter=("status","appointment_date",DateAppointmentFilter)
    list_editable=("status",)
    search_fields=("reason",)
    ordering=("appointment_date",)
    list_per_page=2
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Participants', {'fields': ('doctor', 'patient')}),
        ('Planification', {
            'fields': ('appointment_date', 'duration_minutes', 'status'),
        }),
        ('Dossier', {'fields': ('reason', 'prescription')}),
        ('Suivi', {'fields': ('created_at', 'updated_at')}),

     )
    readonly_fields = ('created_at', 'updated_at')