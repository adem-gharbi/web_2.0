"""URL configuration for workshopadem project."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from AccountApp.api_views import (
    DoctorViewSet,
    PatientViewSet,
    SpecialtyViewSet,
    UserViewSet,
)
from AppointmentApp.api_views import AppointmentViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'specialties', SpecialtyViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'patients', PatientViewSet)
router.register(r'appointments', AppointmentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', include('AccountApp.urls')),
    path('rdv/', include('AppointmentApp.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
