
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
import re

from .models import (
    Etudiant,
    Entreprise,
    OffreStage,
    OffreEmploi,
)


# ==================================================
# 1. GENERER UN NOM D'UTILISATEUR
# ==================================================

def generer_username(email):
    base = re.sub(
        r'[^a-zA-Z0-9_.+-]',
        '',
        email.split('@')[0]
    )

    base = base or 'utilisateur'
    username = base
    compteur = 1

    while User.objects.filter(username=username).exists():
        username = f"{base}{compteur}"
        compteur += 1

    return username


# ==================================================
# 2. INSCRIPTION ETUDIANT
# ==================================================

class InscriptionEtudiantForm(UserCreationForm):

    username = None

    nom = forms.CharField(max_length=100, label="Nom")
    prenom = forms.CharField(max_length=100, label="Prénom")
    email = forms.EmailField(label="Adresse e-mail")
    telephone = forms.CharField(
        max_length=20,
        label="Téléphone",
        required=False
    )
    formation = forms.CharField(
        max_length=150,
        label="Formation"
    )

    class Meta:
        model = User
        fields = (
            'nom',
            'prenom',
            'email',
            'telephone',
            'formation',
            'password1',
            'password2',
        )

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Cette adresse e-mail est déjà utilisée."
            )

        if Etudiant.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Cette adresse appartient déjà à un étudiant."
            )

        if Entreprise.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Cette adresse appartient déjà à une entreprise."
            )

        return email

    @transaction.atomic
    def save(self, commit=True):
        utilisateur = super().save(commit=False)
        email = self.cleaned_data['email']

        utilisateur.email = email
        utilisateur.username = generer_username(email)

        if commit:
            utilisateur.save()

            Etudiant.objects.create(
                utilisateur=utilisateur,
                nom=self.cleaned_data['nom'],
                prenom=self.cleaned_data['prenom'],
                email=email,
                telephone=self.cleaned_data['telephone'],
                formation=self.cleaned_data['formation'],
            )

        return utilisateur


# ==================================================
# 3. INSCRIPTION ENTREPRISE
# ==================================================

class InscriptionEntrepriseForm(UserCreationForm):

    username = None

    nom = forms.CharField(
        max_length=150,
        label="Nom de l'entreprise"
    )
    email = forms.EmailField(
        label="Adresse e-mail professionnelle"
    )
    telephone = forms.CharField(
        max_length=20,
        label="Téléphone",
        required=False
    )
    adresse = forms.CharField(
        max_length=200,
        label="Adresse"
    )
    secteur_activite = forms.CharField(
        max_length=100,
        label="Secteur d'activité"
    )
    description = forms.CharField(
        label="Description de l'entreprise",
        widget=forms.Textarea,
        required=False
    )

    class Meta:
        model = User
        fields = (
            'nom',
            'email',
            'telephone',
            'adresse',
            'secteur_activite',
            'description',
            'password1',
            'password2',
        )

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Cette adresse e-mail est déjà utilisée."
            )

        if Etudiant.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Cette adresse appartient déjà à un étudiant."
            )

        if Entreprise.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Cette adresse appartient déjà à une entreprise."
            )

        return email

    @transaction.atomic
    def save(self, commit=True):
        utilisateur = super().save(commit=False)
        email = self.cleaned_data['email']

        utilisateur.email = email
        utilisateur.username = generer_username(email)

        if commit:
            utilisateur.save()

            Entreprise.objects.create(
                utilisateur=utilisateur,
                nom=self.cleaned_data['nom'],
                email=email,
                telephone=self.cleaned_data['telephone'],
                adresse=self.cleaned_data['adresse'],
                secteur_activite=self.cleaned_data['secteur_activite'],
                description=self.cleaned_data['description'],
            )

        return utilisateur


# ==================================================
# 4. FORMULAIRE OFFRE DE STAGE
# ==================================================

class OffreStageForm(forms.ModelForm):

    class Meta:
        model = OffreStage
        fields = [
            'titre',
            'description',
            'domaine',
            'lieu',
            'date_limite',
            'duree',
            'niveau_etude',
        ]

        labels = {
            'titre': "Titre de l'offre",
            'description': "Description",
            'domaine': "Domaine",
            'lieu': "Lieu",
            'date_limite': "Date limite",
            'duree': "Durée du stage",
            'niveau_etude': "Niveau d'étude",
        }

        widgets = {
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Stage développeur Python'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5
            }),
            'domaine': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Informatique'
            }),
            'lieu': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Dakar'
            }),
            'date_limite': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'duree': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : 3 mois'
            }),
            'niveau_etude': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Licence 3'
            }),
        }


# ==================================================
# 5. FORMULAIRE OFFRE D'EMPLOI
# ==================================================

class OffreEmploiForm(forms.ModelForm):

    class Meta:
        model = OffreEmploi
        fields = [
            'titre',
            'description',
            'domaine',
            'lieu',
            'date_limite',
            'type_contrat',
            'niveau_etude',
        ]

        labels = {
            'titre': "Titre de l'offre",
            'description': "Description",
            'domaine': "Domaine",
            'lieu': "Lieu",
            'date_limite': "Date limite",
            'type_contrat': "Type de contrat",
            'niveau_etude': "Niveau d'étude",
        }

        widgets = {
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Développeur web'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5
            }),
            'domaine': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Informatique'
            }),
            'lieu': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Dakar'
            }),
            'date_limite': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'type_contrat': forms.Select(attrs={
                'class': 'form-control'
            }),
            'niveau_etude': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex : Bac +3'
            }),
        }
