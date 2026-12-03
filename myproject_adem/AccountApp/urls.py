from django.urls import path,include
from AppointmentApp import home
from .views import * 

 



urlpatterns = [
    path('home/ <str:name>', views.home, name='homePage'),
  #  path('specialities/',listSpecialities,name="listeSpecialities")
    path('specialities/',listSpecialitiesView.as_view(),name="listeSpecialities")

    path('specialities/ <int:id>',detailSpeciality,name="detailSpeciality")

    path('specialities/create',AddspecialityView.as_view(),name="createspeciality")
     
]