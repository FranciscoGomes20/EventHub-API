from django.test import TestCase # type: ignore

# Create your tests here.
from django.urls import reverse # type: ignore
from rest_framework import status # type: ignore
from rest_framework.test import APITestCase # type: ignore
from django.contrib.auth.models import User # type: ignore
from .models import Event

class EventTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='seu-user', password='sua-senha')
        self.client.force_authenticate(user=self.user)

    def test_create_event(self):
        url = reverse('event-list')
        data = {
            'title': 'Meu Evento Docker',
            'description': 'Testando a API',
            'date': '2026-12-31T20:00:00Z',
            'location': 'Escritório'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Event.objects.count(), 1)