from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from . import views

urlpatterns = [
    path(
        'login/',
        LoginView.as_view(
            template_name='registration/login.html',
            redirect_authenticated_user=True,
            next_page='home',
        ),
        name='login',
    ),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('', views.HomeView.as_view(), name='home'),
    path('bonjour/<str:classe>/', views.bonjour, name='bonjour'),
    path('medecins/', views.ListMedecin.as_view(), name='listmedecins'),
    path('medecins/<int:doctor_id>/', views.DetailMedecin, name='detailmedecin'),
    path('specialities/', views.ListSpecialityView.as_view(), name='listeSpecialities'),
    path('specialities/create', views.AddspecialityView.as_view(), name='createspeciality'),
    path('specialities/<int:id>', views.detailSpeciality, name='detailSpeciality'),
    path('patients/', views.ListpatientView.as_view(), name='listpatients'),
    path('patients/ajouter/', views.PatientCreateView.as_view(), name='patient_create'),
    path(
        'patients/<int:patient_id>/modifier/',
        views.PatientUpdateView.as_view(),
        name='patient_update',
    ),
    path(
        'patients/<int:patient_id>/supprimer/',
        views.PatientDeleteView.as_view(),
        name='patient_delete',
    ),
    path('patients/<int:patient_id>/rdvs/', views.MesRDVView.as_view(), name='mes_rdv'),
    path(
        'patients/<int:patient_id>/rdvs/<int:appointment_id>/modifier/',
        views.UpdateRdvView.as_view(),
        name='update_rdv_patient',
    ),
    path(
        'patients/<int:patient_id>/rdvs/<int:appointment_id>/supprimer/',
        views.DeleteRdvView.as_view(),
        name='delete_rdv_patient',
    ),
    
]
