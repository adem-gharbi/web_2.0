from django.urls import path, re_path

from . import views

urlpatterns = [
    path('', views.AppointmentListView.as_view(), name='liste_rdv'),
    path('detail/<int:pk>/', views.AppointmentDetailView.as_view(), name='detail_rdv_generic'),
    re_path(
        r'^rendez-vous/(?P<status>en-attente|confirme|annule)/$',
        views.rendezvous_par_statut,
        name='rdv_status',
    ),
    path('<int:patient_id>/nouveau/', views.PrendreRdv.as_view(), name='prendre_rdv'),
    path('<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name='detail_rdv'),
    path('<int:patient_id>/<int:pk>/modifier/', views.UpdateRdv.as_view(), name='update_rdv'),
    path('<int:patient_id>/<int:rdv_id>/annuler/', views.annuler_rdv, name='annuler_rdv'),
    path('<int:patient_id>/<int:pk>/supprimer/', views.DeleteRdv.as_view(), name='delete_rdv'),
]
