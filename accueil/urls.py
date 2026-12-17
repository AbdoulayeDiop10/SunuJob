
from django.urls import path
from . import views

app_name = 'accueil'

urlpatterns = [

    path(
        '',
        views.home,
        name='home'
    ),

    path(
        'inscription/',
        views.inscription,
        name='inscription'
    ),

    path(
        'connexion/',
        views.connexion,
        name='connexion'
    ),

    path(
        'deconnexion/',
        views.deconnexion,
        name='deconnexion'
    ),

    path(
        'offre/<str:type_offre>/<int:pk>/',
        views.detail_offre,
        name='detail_offre'
    ),

    path(
        'postuler/<str:type_offre>/<int:pk>/',
        views.postuler,
        name='postuler'
    ),

    path(
        'mes-candidatures/',
        views.mes_candidatures,
        name='mes_candidatures'
    ),

    path(
        'tableau-entreprise/',
        views.tableau_entreprise,
        name='tableau_entreprise'
    ),

    path(
        'publier-offre/',
        views.publier_offre,
        name='publier_offre'
    ),

    path(
        'modifier-offre/<str:type_offre>/<int:pk>/',
        views.modifier_offre,
        name='modifier_offre'
    ),

    path(
        'supprimer-offre/<str:type_offre>/<int:pk>/',
        views.supprimer_offre,
        name='supprimer_offre'
    ),

    path(
        'candidature/<int:pk>/changer-statut/',
        views.changer_statut_candidature,
        name='changer_statut_candidature'
    ),

    path(
        'detail-candidat/<int:pk>/',
        views.detail_candidat,
        name='detail_candidat'
    ),

]
