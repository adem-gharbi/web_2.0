from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta

from .models import Doctor, Patient, User


class FrontOfficeTests(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create_user(
            username='patient_test',
            password='secret123',
            national_id='12345678',
            phone='22123456',
            birth_date=timezone.localdate() - timedelta(days=3650),
        )
        User.objects.create_user(
            username='manager_test',
            password='manager_secret123',
            is_staff=True,
        )
        self.client.login(username='manager_test', password='manager_secret123')

    def test_patient_list_page(self):
        response = self.client.get(reverse('listpatients'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'patient_test')

    def test_create_patient_stores_a_hashed_password(self):
        response = self.client.post(reverse('patient_create'), {
            'username': 'nouveau_patient',
            'first_name': 'Nouveau',
            'last_name': 'Patient',
            'email': 'nouveau@example.test',
            'national_id': '87654321',
            'phone': '22987654',
            'birth_date': (timezone.localdate() - timedelta(days=5000)).isoformat(),
            'password1': 'V3ryStrong!Patient2026',
            'password2': 'V3ryStrong!Patient2026',
        })
        self.assertRedirects(response, reverse('listpatients'))
        new_patient = Patient.objects.get(username='nouveau_patient')
        self.assertTrue(new_patient.check_password('V3ryStrong!Patient2026'))

    def test_create_patient_rejects_invalid_identifiers_and_future_birth_date(self):
        response = self.client.post(reverse('patient_create'), {
            'username': 'patient_invalide',
            'national_id': '1234567',
            'phone': '1234abcd',
            'birth_date': (timezone.localdate() + timedelta(days=1)).isoformat(),
            'password1': 'V3ryStrong!Patient2026',
            'password2': 'V3ryStrong!Patient2026',
        })
        self.assertEqual(response.status_code, 200)
        form_errors = response.context['form'].errors
        self.assertIn(
            'Le numéro national doit contenir exactement 8 chiffres.',
            form_errors['national_id'],
        )
        self.assertIn(
            'Le numéro de téléphone doit contenir exactement 8 chiffres.',
            form_errors['phone'],
        )
        self.assertIn(
            'La date de naissance ne peut pas être dans le futur.',
            form_errors['birth_date'],
        )
        self.assertFalse(Patient.objects.filter(username='patient_invalide').exists())

    def test_patient_forms_render_browser_input_constraints(self):
        create_response = self.client.get(reverse('patient_create'))
        update_response = self.client.get(
            reverse('patient_update', kwargs={'patient_id': self.patient.pk})
        )
        for response in (create_response, update_response):
            with self.subTest(path=response.request['PATH_INFO']):
                self.assertContains(response, 'inputmode="numeric"')
                self.assertContains(response, 'pattern="[0-9]{8}"')
                self.assertContains(response, 'maxlength="8"')
                self.assertContains(
                    response,
                    f'max="{timezone.localdate().isoformat()}"',
                )

    def test_update_patient(self):
        response = self.client.post(
            reverse('patient_update', kwargs={'patient_id': self.patient.pk}),
            {
                'username': 'patient_modifie',
                'first_name': 'Patient',
                'last_name': 'Modifie',
                'email': '',
                'national_id': self.patient.national_id,
                'phone': '22987654',
                'birth_date': self.patient.birth_date.isoformat(),
            },
        )
        self.assertRedirects(response, reverse('listpatients'))
        self.patient.refresh_from_db()
        self.assertEqual(self.patient.username, 'patient_modifie')
        self.assertEqual(self.patient.phone, '22987654')

    def test_delete_patient_requires_confirmation(self):
        delete_url = reverse('patient_delete', kwargs={'patient_id': self.patient.pk})
        response = self.client.get(delete_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'ne peut pas être annulée')

        response = self.client.post(delete_url)
        self.assertRedirects(response, reverse('listpatients'))
        self.assertFalse(Patient.objects.filter(pk=self.patient.pk).exists())

    def test_home_page_displays_dashboard(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Tableau de bord')
        self.assertEqual(response.context['patient_count'], 1)
        self.assertEqual(response.context['appointment_count'], 0)
        self.assertContains(response, reverse('listpatients'))
        self.assertContains(response, reverse('liste_rdv'))

    def test_appointment_list_page(self):
        response = self.client.get(reverse('liste_rdv'))
        self.assertEqual(response.status_code, 200)

    def test_anonymous_user_is_redirected_to_login(self):
        self.client.logout()
        for url in ('/', reverse('liste_rdv')):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertRedirects(
                    response,
                    f"{reverse('login')}?next={url}",
                    fetch_redirect_response=False,
                )

    def test_login_and_logout(self):
        self.client.logout()
        response = self.client.post(reverse('login'), {
            'username': 'patient_test',
            'password': 'secret123',
        })
        self.assertRedirects(response, reverse('home'))
        self.assertIn('_auth_user_id', self.client.session)

        response = self.client.post(reverse('logout'))
        self.assertRedirects(response, reverse('login'))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_patient_appointments_page(self):
        response = self.client.get(
            reverse('mes_rdv', kwargs={'patient_id': self.patient.pk})
        )
        self.assertEqual(response.status_code, 200)

    def test_missing_patient_returns_404(self):
        response = self.client.get(
            reverse('mes_rdv', kwargs={'patient_id': 999999})
        )
        self.assertEqual(response.status_code, 404)
