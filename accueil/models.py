
from django.db import models
from django.contrib.auth.models import User
from django.db.models import Q
from django.core.exceptions import ValidationError


# ==================================================
# 1. PROFIL ETUDIANT
# ==================================================

class Etudiant(models.Model):

    utilisateur = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profil_etudiant'
    )

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    telephone = models.CharField(
        max_length=20,
        blank=True
    )

    formation = models.CharField(max_length=150)

    competences = models.TextField(blank=True)

    date_inscription = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"


# ==================================================
# 2. PROFIL ENTREPRISE
# ==================================================

class Entreprise(models.Model):

    utilisateur = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profil_entreprise'
    )

    nom = models.CharField(max_length=150)

    email = models.EmailField(unique=True)

    telephone = models.CharField(
        max_length=20,
        blank=True
    )

    adresse = models.CharField(max_length=200)

    secteur_activite = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom


# ==================================================
# 3. MODELE COMMUN AUX OFFRES
# ==================================================

class OffreBase(models.Model):

    entreprise = models.ForeignKey(
        Entreprise,
        on_delete=models.CASCADE,
        related_name='%(class)s_offres'
    )

    titre = models.CharField(max_length=200)

    description = models.TextField()

    domaine = models.CharField(max_length=150)

    lieu = models.CharField(max_length=150)

    date_publication = models.DateTimeField(auto_now_add=True)

    date_limite = models.DateField(
        null=True,
        blank=True
    )

    active = models.BooleanField(default=True)

    class Meta:
        abstract = True
        ordering = ['-date_publication']

    def __str__(self):
        return self.titre


# ==================================================
# 4. OFFRES DE STAGE
# ==================================================

class OffreStage(OffreBase):

    duree = models.CharField(
        max_length=100,
        blank=True
    )

    niveau_etude = models.CharField(
        max_length=100,
        blank=True
    )


# ==================================================
# 5. OFFRES D'EMPLOI
# ==================================================

class OffreEmploi(OffreBase):

    TYPE_CONTRAT_CHOICES = [
        ('CDI', 'CDI'),
        ('CDD', 'CDD'),
        ('Freelance', 'Freelance'),
        ('Temporaire', 'Temporaire'),
    ]

    type_contrat = models.CharField(
        max_length=30,
        choices=TYPE_CONTRAT_CHOICES,
        default='CDI'
    )

    niveau_etude = models.CharField(
        max_length=100,
        blank=True
    )


# ==================================================
# 6. CANDIDATURES
# ==================================================

class Candidature(models.Model):

    STATUT_CHOICES = [
        ('soumise', 'Soumise'),
        ('en_cours', 'En cours d’étude'),
        ('acceptee', 'Acceptée'),
        ('refusee', 'Refusée'),
    ]

    etudiant = models.ForeignKey(
        Etudiant,
        on_delete=models.CASCADE,
        related_name='candidatures'
    )

    offre_stage = models.ForeignKey(
        OffreStage,
        on_delete=models.CASCADE,
        related_name='candidatures',
        null=True,
        blank=True
    )

    offre_emploi = models.ForeignKey(
        OffreEmploi,
        on_delete=models.CASCADE,
        related_name='candidatures',
        null=True,
        blank=True
    )

    date_candidature = models.DateTimeField(auto_now_add=True)

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='soumise'
    )

    lettre_motivation = models.TextField(blank=True)

    class Meta:
        ordering = ['-date_candidature']

        constraints = [

            models.CheckConstraint(
                condition=(
                    Q(
                        offre_stage__isnull=False,
                        offre_emploi__isnull=True
                    )
                    |
                    Q(
                        offre_stage__isnull=True,
                        offre_emploi__isnull=False
                    )
                ),
                name='candidature_une_seule_offre'
            ),

            models.UniqueConstraint(
                fields=['etudiant', 'offre_stage'],
                condition=Q(offre_stage__isnull=False),
                name='unique_candidature_stage'
            ),

            models.UniqueConstraint(
                fields=['etudiant', 'offre_emploi'],
                condition=Q(offre_emploi__isnull=False),
                name='unique_candidature_emploi'
            ),
        ]

    def clean(self):

        if bool(self.offre_stage_id) == bool(self.offre_emploi_id):
            raise ValidationError(
                "Une candidature doit concerner exactement une offre."
            )

    def __str__(self):
        return f"{self.etudiant} - Candidature #{self.pk}"
