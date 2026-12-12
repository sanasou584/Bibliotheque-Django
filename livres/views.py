from django.shortcuts import render, get_object_or_404, redirect
from django.db import transaction
from django.contrib import messages

from .models import Livre
from .forms import LivreForm, LivreModificationForm, EmpruntForm

def liste_livres(request):
    livres = Livre.objects.filter(disponible=True)

    return render(
        request,
        'livres/liste_livres.html',
        {'livres': livres}
    )

def detail_livre(request, id):
    livre = get_object_or_404(Livre, id=id)

    return render(
        request,
        'livres/detail_livre.html',
        {'livre': livre}
    )

def ajouter_livre(request):

    if request.method == 'POST':
        form = LivreForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('livres:liste_livres')

    else:
        form = LivreForm()

    return render(
        request,
        'livres/ajouter_livre.html',
        {'form': form}
    )

def update_livre(request, id):
    livre = get_object_or_404(Livre, id=id)

    if request.method == 'POST':
        form = LivreModificationForm(
            request.POST,
            instance=livre
        )

        if form.is_valid():
            livre = form.save(commit=False)
            livre.save(update_fields=[
                'titre',
                'auteur',
                'date_publication'
            ])
            return redirect('livres:detail_livre', id=id)

    else:
        form = LivreModificationForm(instance=livre)

    return render(
        request,
        'livres/update_livre.html',
        {'form': form, 'livre': livre}
    )

def livres_non_disponibles(request):
    livres = Livre.objects.filter(disponible=False)

    return render(
        request,
        'livres/livres_non_disponibles.html',
        {'livres': livres}
    )

def emprunter_livre(request, id):
    livre = get_object_or_404(Livre, id=id)

    if not livre.disponible:
        messages.error(request, "Ce livre est indisponible.")
        return redirect('livres:detail_livre', id=id)

    if request.method == 'POST':
        form = EmpruntForm(request.POST)

        if form.is_valid():
            with transaction.atomic():

                modifie = Livre.objects.filter(
                    id=id,
                    disponible=True
                ).update(disponible=False)

                if modifie:
                    emprunt = form.save(commit=False)
                    emprunt.livre = livre
                    emprunt.save()

                    return redirect('livres:livres_non_disponibles')

            form.add_error(None, "Ce livre a déjà été emprunté.")

    else:
        form = EmpruntForm()

    return render(
        request,
        'livres/emprunter_livre.html',
        {'form': form, 'livre': livre}
    )