from django.http import Http404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from AccountApp.models import Patient
from .forms import AppointmentForm
from .models import Appointment


STATUS_URL_TO_MODEL = {
    'en-attente': Appointment.Status.PENDING,
    'confirme': Appointment.Status.CONFIRMED,
    'annule': Appointment.Status.CANCELLED,
}


@login_required
def rendezvous_par_statut(request, status):
    model_status = STATUS_URL_TO_MODEL[status]
    rendezvous = Appointment.objects.filter(status=model_status)
    return render(request, 'appointment/liste_rdv.html', {
        'liste_rdv': rendezvous,
        'status': status,
    })


@login_required
def DetailRdv(request, patient_id, rdv_id):
    rendezvous = Appointment.objects.select_related('doctor', 'patient').filter(
        pk=rdv_id,
        patient_id=patient_id,
    ).first()
    if rendezvous is None:
        raise Http404("Rendez-vous introuvable pour ce patient.")
    return render(request, 'appointment/detail_rdv.html', {'rdv': rendezvous})


class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointment/liste_rdv.html'
    context_object_name = 'liste_rdv'


class AppointmentDetailView(LoginRequiredMixin, DetailView):
    model = Appointment
    template_name = 'appointment/detail_rdv.html'
    context_object_name = 'rdv'


class PrendreRdv(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointment/form_rdv.html'

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, pk=kwargs['patient_id'])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.patient = self.patient
        form.instance.status = Appointment.Status.PENDING
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('mes_rdv', kwargs={'patient_id': self.patient.pk})


class UpdateRdv(LoginRequiredMixin, UpdateView):
    model = Appointment
    template_name = 'appointment/form_rdv.html'
    fields = ('appointment_date', 'reason')

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, pk=kwargs['patient_id'])
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Appointment.objects.filter(
            patient=self.patient,
            status=Appointment.Status.PENDING,
        )

    def get_success_url(self):
        return reverse_lazy('mes_rdv', kwargs={'patient_id': self.patient.pk})


@login_required
def annuler_rdv(request, patient_id, rdv_id):
    if request.method != 'POST':
        return redirect('mes_rdv', patient_id=patient_id)
    rendezvous = get_object_or_404(
        Appointment,
        pk=rdv_id,
        patient_id=patient_id,
    )
    rendezvous.status = Appointment.Status.CANCELLED
    rendezvous.save(update_fields=['status'])
    return redirect('mes_rdv', patient_id=patient_id)


class DeleteRdv(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'appointment/confirm_delete_rdv.html'
    success_url = reverse_lazy('listpatients')

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, pk=kwargs['patient_id'])
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Appointment.objects.filter(patient=self.patient)
