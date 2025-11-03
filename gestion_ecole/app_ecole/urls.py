from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('accueil/', views.index, name='index'),
    # classes
    path('classes/', views.classes_list, name='classes_list'),
    path('classes/add/', views.classe_create, name='classe_create'),
    path('classes/<int:pk>/edit/', views.classe_update, name='classe_update'),
    path('classes/<int:pk>/delete/', views.classe_delete, name='classe_delete'),
    # etudiants
    path('etudiants/', views.etudiants_list, name='etudiants_list'),
    path('etudiants/add/', views.etudiant_create, name='etudiant_create'),
    path('etudiants/<int:pk>/edit/', views.etudiant_update, name='etudiant_update'),
    path('etudiants/<int:pk>/delete/', views.etudiant_delete, name='etudiant_delete'),
    # inscriptions
    path('inscriptions/', views.inscriptions_list, name='inscriptions_list'),
    path('inscriptions/add/', views.inscription_create, name='inscription_create'),
    path('inscriptions/<int:pk>/edit/', views.inscription_update, name='inscription_update'),
    path('inscriptions/<int:pk>/delete/', views.inscription_delete, name='inscription_delete'),
]
