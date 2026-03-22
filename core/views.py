# core/views.py
from django.shortcuts import render
from projets.models import Projet, Competence


def accueil(request):
    projets_vedette = Projet.objects.filter(en_vedette=True)[:4]
    return render(request, 'core/accueil.html', {
        'projets_vedette': projets_vedette,
    })


def cv(request):
    competences_backend = Competence.objects.filter(categorie='backend')
    competences_frontend = Competence.objects.filter(categorie='frontend')
    competences_devops = Competence.objects.filter(categorie='devops')
    competences_database = Competence.objects.filter(categorie='database')
    return render(request, 'core/cv.html', {
        'competences_backend': competences_backend,
        'competences_frontend': competences_frontend,
        'competences_devops': competences_devops,
        'competences_database': competences_database,
    })