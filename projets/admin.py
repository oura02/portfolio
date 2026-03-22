# projets/admin.py
from django.contrib import admin
from .models import Projet, Technologie, Competence


@admin.register(Technologie)
class TechnologieAdmin(admin.ModelAdmin):
    list_display = ['nom', 'couleur']

@admin.register(Projet)
class ProjetAdmin(admin.ModelAdmin):
    list_display = ['titre', 'categorie', 'en_vedette', 'ordre']
    list_editable = ['en_vedette', 'ordre']
    list_filter = ['categorie', 'en_vedette']
    filter_horizontal = ['technologies']

@admin.register(Competence)
class CompetenceAdmin(admin.ModelAdmin):
    list_display = ['nom', 'niveau', 'categorie', 'ordre']
    list_editable = ['niveau', 'ordre']
    list_filter = ['categorie']