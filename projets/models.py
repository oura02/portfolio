# projets/models.py
from django.db import models


class Technologie(models.Model):
    nom = models.CharField(max_length=50)
    couleur = models.CharField(max_length=7, default='#0D2B55')
    icone = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.nom

    class Meta:
        ordering = ['nom']


class Projet(models.Model):
    CATEGORIE_CHOICES = [
        ('backend', 'Backend Django'),
        ('api', 'API REST'),
        ('fullstack', 'Full Stack'),
        ('autre', 'Autre'),
    ]

    titre = models.CharField(max_length=200)
    description_courte = models.CharField(max_length=300)
    description_longue = models.TextField(blank=True)
    technologies = models.ManyToManyField(Technologie, related_name='projets')
    categorie = models.CharField(max_length=20, choices=CATEGORIE_CHOICES, default='backend')
    url_github = models.URLField(blank=True)
    url_demo = models.URLField(blank=True)
    image = models.ImageField(upload_to='projets/', blank=True, null=True)
    en_vedette = models.BooleanField(default=False)
    ordre = models.IntegerField(default=0)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre

    class Meta:
        ordering = ['ordre', '-date_creation']


class Competence(models.Model):
    CATEGORIE_CHOICES = [
        ('backend', 'Backend'),
        ('frontend', 'Frontend'),
        ('devops', 'DevOps'),
        ('database', 'Base de données'),
        ('autre', 'Autre'),
    ]

    nom = models.CharField(max_length=100)
    niveau = models.IntegerField(default=80)  # 0-100
    categorie = models.CharField(max_length=20, choices=CATEGORIE_CHOICES)
    ordre = models.IntegerField(default=0)

    def __str__(self):
        return self.nom

    class Meta:
        ordering = ['categorie', 'ordre']