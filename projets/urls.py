# projets/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'projets'

router = DefaultRouter()
router.register(r'projets', views.ProjetViewSet, basename='projet-api')

urlpatterns = [
    path('', views.liste_projets, name='liste'),
    path('<int:pk>/', views.detail_projet, name='detail'),
    path('api/', include(router.urls)),
]