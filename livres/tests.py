from django.test import TestCase
from django.urls import reverse
from datetime import date

from .models import Livre, Emprunt


class LivreTestCase(TestCase):

    def setUp(self):
        self.livre = Livre.objects.create(
            titre="Django",
            auteur="Auteur Test",
            date_publication=date(2024, 1, 1)
        )

    def test_liste_livres(self):
        response = self.client.get(
            reverse('livres:liste_livres')
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django")

    def test_ajouter_livre(self):
        response = self.client.post(
            reverse('livres:ajouter_livre'),
            {
                'titre': 'Nouveau Livre',
                'auteur': 'Auteur',
                'date_publication': '2024-11-01',
                'disponible': True
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Livre.objects.count(), 2)

    def test_emprunter_livre(self):
        response = self.client.post(
            reverse('livres:emprunter_livre',
                    args=[self.livre.id]),
            {'nom_emprunteur': 'Ahmed'}
        )

        self.assertEqual(response.status_code, 302)

        self.livre.refresh_from_db()

        self.assertFalse(self.livre.disponible)
        self.assertEqual(Emprunt.objects.count(), 1)

    def test_double_emprunt(self):
        url = reverse(
            'livres:emprunter_livre',
            args=[self.livre.id]
        )

        self.client.post(
            url,
            {'nom_emprunteur': 'Ahmed'}
        )

        self.client.post(
            url,
            {'nom_emprunteur': 'Ali'}
        )

        self.assertEqual(Emprunt.objects.count(), 1)