
from django.contrib import admin
from .models import (
    Etudiant,
    Entreprise,
    OffreStage,
    OffreEmploi,
    Candidature,
)


@admin.register(Etudiant)
class EtudiantAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'email', 'formation')
    search_fields = ('nom', 'prenom', 'email')


@admin.register(Entreprise)
class EntrepriseAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'secteur_activite')
    search_fields = ('nom', 'email')


@admin.register(OffreStage)
class OffreStageAdmin(admin.ModelAdmin):
    list_display = ('titre', 'entreprise', 'lieu', 'active')
    list_filter = ('active', 'lieu')
    search_fields = ('titre', 'domaine')


@admin.register(OffreEmploi)
class OffreEmploiAdmin(admin.ModelAdmin):
    list_display = ('titre', 'entreprise', 'type_contrat', 'lieu', 'active')
    list_filter = ('active', 'type_contrat', 'lieu')
    search_fields = ('titre', 'domaine')


@admin.register(Candidature)
class CandidatureAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'offre_stage', 'offre_emploi', 'statut', 'date_candidature')
    list_filter = ('statut', 'date_candidature')
    search_fields = ('etudiant__nom', 'etudiant__prenom')
