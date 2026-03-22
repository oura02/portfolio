# projets/views.py
from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets
from rest_framework.serializers import ModelSerializer
from .models import Projet, Technologie, Competence


def liste_projets(request):
    projets = Projet.objects.all().prefetch_related('technologies')
    categories = Projet.CATEGORIE_CHOICES
    categorie = request.GET.get('categorie', '')
    if categorie:
        projets = projets.filter(categorie=categorie)
    return render(request, 'projets/liste.html', {
        'projets': projets,
        'categories': categories,
        'categorie_active': categorie,
    })


def detail_projet(request, pk):
    projet = get_object_or_404(Projet, pk=pk)
    return render(request, 'projets/detail.html', {
        'projet': projet,
    })


# ── API REST ────────────────────────────────────────────────────
class ProjetSerializer(ModelSerializer):
    class Meta:
        model = Projet
        fields = ['id', 'titre', 'description_courte',
                  'categorie', 'url_github', 'url_demo', 'en_vedette']


class ProjetViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Projet.objects.all()
    serializer_class = ProjetSerializer