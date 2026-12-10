from django.http import Http404, HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView
from AppointmentApp.models import Appointment

from AppointmentApp.forms import AppointmentForm
from .forms import PatientCreateForm, PatientUpdateForm
from .models import Doctor, Patient, Specialty


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'account/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient_count'] = Patient.objects.count()
        context['appointment_count'] = Appointment.objects.count()
        return context


class ListSpecialityView(LoginRequiredMixin, ListView):
    model = Specialty
    template_name = "account/liste.html"
    context_object_name = 'specialities'


class AddspecialityView(LoginRequiredMixin, CreateView):
    model = Specialty
    template_name = "account/form.html"
    fields = '__all__'
    success_url = reverse_lazy('listeSpecialities')


@login_required
def detailSpeciality(req, id):
    try:
        speciality = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404("Cette spécialité n'existe pas !")
    liste_doc = speciality.doctors.all()
    return render(req, 'account/detail_speciality.html',
                  {'spec': speciality, 'doctors': liste_doc})


class ListpatientView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = "account/liste_patient.html"
    context_object_name = 'patients'


class PatientCreateView(LoginRequiredMixin, CreateView):
    model = Patient
    form_class = PatientCreateForm
    template_name = 'account/patient_form.html'
    success_url = reverse_lazy('listpatients')


class PatientUpdateView(LoginRequiredMixin, UpdateView):
    model = Patient
    form_class = PatientUpdateForm
    template_name = 'account/patient_form.html'
    pk_url_kwarg = 'patient_id'
    success_url = reverse_lazy('listpatients')


class PatientDeleteView(LoginRequiredMixin, DeleteView):
    model = Patient
    template_name = 'account/patient_confirm_delete.html'
    pk_url_kwarg = 'patient_id'
    success_url = reverse_lazy('listpatients')


class ListMedecin(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = 'account/liste_medecins.html'
    context_object_name = 'medecins'

    def get_queryset(self):
        return Doctor.objects.all().order_by('username')


@login_required
def DetailMedecin(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    rendezvous = doctor.appointments.select_related('patient').all()
    return render(request, 'account/detail_medecin.html', {
        'medecin': doctor,
        'rendezvous': rendezvous,
    })


class MesRDVView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'account/RendezVousByPatient.html'
    context_object_name = 'liste_rdv'

    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['patient_id'])
        return Appointment.objects.filter(patient=self.patient).order_by('appointment_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class UpdateRdvView(LoginRequiredMixin, UpdateView):
    model = Appointment
    template_name = 'account/update_rdv.html'
    form_class = AppointmentForm
   # fields = ['appointment_date', 'reason', ]
    pk_url_kwarg = 'appointment_id'

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, pk=kwargs['patient_id'])
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Appointment.objects.filter(patient=self.patient)

    def get_success_url(self):
        return reverse_lazy(
            'mes_rdv',
            kwargs={'patient_id': self.patient.pk},
        )

class DeleteRdvView(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'account/delete_rdv.html'
    pk_url_kwarg = 'appointment_id'

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, pk=kwargs['patient_id'])
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Appointment.objects.filter(patient=self.patient)

    def get_success_url(self):
        return reverse_lazy(
            'mes_rdv',
            kwargs={'patient_id': self.patient.pk},
        )
