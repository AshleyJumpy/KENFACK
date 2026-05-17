"""
URLs de l'application EduSoutien
"""

from django.urls import path
from . import views

urlpatterns = [
    # Pages publiques
    path('', views.page_accueil, name='accueil'),
    path('inscription/', views.page_inscription, name='inscription'),
    path('connexion/', views.page_connexion, name='connexion'),
    path('deconnexion/', views.page_deconnexion, name='deconnexion'),

    # Tableau de bord
    path('tableau-de-bord/', views.tableau_de_bord, name='tableau_de_bord'),

    # Classes
    path('creer-classe/', views.creer_classe, name='creer_classe'),
    path('rejoindre-classe/', views.rejoindre_classe, name='rejoindre_classe'),
    path('classe/<int:pk>/', views.detail_classe, name='detail_classe'),

    # Cours
    path('classe/<int:classe_pk>/publier-cours/', views.publier_cours, name='publier_cours'),

    # Devoirs
    path('classe/<int:classe_pk>/creer-devoir/', views.creer_devoir, name='creer_devoir'),
    path('devoir/<int:devoir_pk>/soumettre/', views.soumettre_devoir, name='soumettre_devoir'),
    path('soumission/<int:soumission_pk>/corriger/', views.corriger_devoir, name='corriger_devoir'),

    # Grille d'évaluation
    path('devoir/<int:devoir_pk>/generer-grille/', views.generer_grille, name='generer_grille'),
    path('devoir/<int:devoir_pk>/sauvegarder-grille/', views.sauvegarder_grille, name='sauvegarder_grille'),

    # Notes
    path('mes-notes/', views.mes_notes, name='mes_notes'),
]
