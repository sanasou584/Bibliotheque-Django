from django.db import models
from django.utils import timezone


class Livre(models.Model):
    
    titre = models.CharField(max_length=200)

    auteur = models.CharField(max_length=200)

    date_publication = models.DateField()
    disponible = models.BooleanField(default=True)
    def __str__(self):
        return self.titre

class Emprunt(models.Model):
    nom_emprunteur=models.CharField(max_length=200)
    date_emprunt=models.DateField (default=timezone.localdate)
    livre =models.ForeignKey(Livre,on_delete=models.CASCADE)


# Create your models here.
