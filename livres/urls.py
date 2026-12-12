from django.urls import path
from . import views

app_name = 'livres'

urlpatterns = [
    path('', views.liste_livres, name='liste_livres'),
    path('livre/<int:id>/',views.detail_livre, name='detail_livre'),
    path('ajouter/',views.ajouter_livre, name='ajouter_livre'),
    path('modifier/<int:id>/',views.update_livre, name='update_livre'),
    path('indisponibles/',views.livres_non_disponibles,name='livres_non_disponibles'),
    path('emprunter/<int:id>/',views.emprunter_livre, name='emprunter_livre'),
]