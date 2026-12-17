
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie
from django.http import Http404

from .models import (
    OffreStage,
    OffreEmploi,
    Etudiant,
    Entreprise,
    Candidature,
)

from .forms import (
    InscriptionEtudiantForm,
    InscriptionEntrepriseForm,
    OffreStageForm,
    OffreEmploiForm,
)


# ==================================================
# 1. REDIRECTION SELON LE PROFIL
# ==================================================

def _rediriger_selon_profil(utilisateur):

    if Etudiant.objects.filter(utilisateur=utilisateur).exists():
        return redirect('accueil:mes_candidatures')

    if Entreprise.objects.filter(utilisateur=utilisateur).exists():
        return redirect('accueil:tableau_entreprise')

    return redirect('accueil:home')


# ==================================================
# 2. PAGE D'ACCUEIL
# ==================================================

def home(request):

    recherche = request.GET.get('q', '').strip()
    type_offre = request.GET.get('type', '')
    lieu = request.GET.get('lieu', '').strip()

    offres_stage = OffreStage.objects.filter(active=True)
    offres_emploi = OffreEmploi.objects.filter(active=True)

    if recherche:
        filtre = (
            Q(titre__icontains=recherche) |
            Q(description__icontains=recherche) |
            Q(domaine__icontains=recherche)
        )

        offres_stage = offres_stage.filter(filtre)
        offres_emploi = offres_emploi.filter(filtre)

    if lieu:
        offres_stage = offres_stage.filter(lieu__icontains=lieu)
        offres_emploi = offres_emploi.filter(lieu__icontains=lieu)

    if type_offre == 'stage':
        offres_emploi = OffreEmploi.objects.none()

    elif type_offre == 'emploi':
        offres_stage = OffreStage.objects.none()

    contexte = {
        'offres_stage': offres_stage,
        'offres_emploi': offres_emploi,
        'recherche': recherche,
        'type_offre': type_offre,
        'lieu': lieu,
    }

    return render(request, 'accueil/index.html', contexte)


# ==================================================
# 3. INSCRIPTION
# ==================================================

@ensure_csrf_cookie
def inscription(request):

    if request.user.is_authenticated:
        return _rediriger_selon_profil(request.user)

    type_compte = (
        request.POST.get('type_compte', 'etudiant')
        if request.method == 'POST'
        else request.GET.get('type', 'etudiant')
    )

    if type_compte not in ['etudiant', 'entreprise']:
        type_compte = 'etudiant'

    if request.method == 'POST':

        if type_compte == 'etudiant':
            formulaire = InscriptionEtudiantForm(request.POST)
        else:
            formulaire = InscriptionEntrepriseForm(request.POST)

        if formulaire.is_valid():

            utilisateur = formulaire.save()
            login(request, utilisateur)

            messages.success(
                request,
                "Votre compte SunuJob a été créé avec succès."
            )

            return _rediriger_selon_profil(utilisateur)

    else:

        if type_compte == 'etudiant':
            formulaire = InscriptionEtudiantForm()
        else:
            formulaire = InscriptionEntrepriseForm()

    return render(
        request,
        'accueil/inscription.html',
        {
            'formulaire': formulaire,
            'type_compte': type_compte,
        }
    )


# ==================================================
# 4. CONNEXION
# ==================================================

@ensure_csrf_cookie
def connexion(request):

    if request.user.is_authenticated:
        return _rediriger_selon_profil(request.user)

    email = ''

    if request.method == 'POST':

        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        if not email or not password:
            messages.error(request, "Veuillez remplir tous les champs.")

        else:

            utilisateur = User.objects.filter(
                email__iexact=email
            ).first()

            utilisateur_connecte = None

            if utilisateur:
                utilisateur_connecte = authenticate(
                    request,
                    username=utilisateur.username,
                    password=password
                )

            if utilisateur_connecte is not None:

                login(request, utilisateur_connecte)

                return _rediriger_selon_profil(
                    utilisateur_connecte
                )

            messages.error(
                request,
                "Adresse e-mail ou mot de passe incorrect."
            )

    return render(
        request,
        'accueil/connexion.html',
        {'email': email}
    )


# ==================================================
# 5. DECONNEXION
# ==================================================

@login_required
@require_POST
def deconnexion(request):

    logout(request)

    messages.success(
        request,
        "Vous êtes déconnecté avec succès."
    )

    return redirect('accueil:home')


# ==================================================
# 6. DETAIL D'UNE OFFRE
# ==================================================

def detail_offre(request, type_offre, pk):

    if type_offre == 'stage':
        offre = get_object_or_404(
            OffreStage,
            pk=pk,
            active=True
        )

    elif type_offre == 'emploi':
        offre = get_object_or_404(
            OffreEmploi,
            pk=pk,
            active=True
        )

    else:
        raise Http404("Type d'offre introuvable.")

    deja_postule = False

    if request.user.is_authenticated:

        etudiant = Etudiant.objects.filter(
            utilisateur=request.user
        ).first()

        if etudiant:
            if type_offre == 'stage':
                deja_postule = Candidature.objects.filter(
                    etudiant=etudiant,
                    offre_stage=offre
                ).exists()
            else:
                deja_postule = Candidature.objects.filter(
                    etudiant=etudiant,
                    offre_emploi=offre
                ).exists()

    return render(
        request,
        'accueil/detail_offre.html',
        {
            'offre': offre,
            'type_offre': type_offre,
            'deja_postule': deja_postule,
        }
    )


# ==================================================
# 7. POSTULER A UNE OFFRE
# ==================================================

@login_required
@require_POST
def postuler(request, type_offre, pk):

    etudiant = Etudiant.objects.filter(
        utilisateur=request.user
    ).first()

    if not etudiant:
        messages.error(
            request,
            "Seuls les étudiants peuvent postuler."
        )
        return redirect('accueil:home')

    if type_offre == 'stage':

        offre = get_object_or_404(
            OffreStage,
            pk=pk,
            active=True
        )

        deja_postule = Candidature.objects.filter(
            etudiant=etudiant,
            offre_stage=offre
        ).exists()

        if deja_postule:
            messages.warning(
                request,
                "Vous avez déjà postulé à cette offre."
            )
        else:
            Candidature.objects.create(
                etudiant=etudiant,
                offre_stage=offre
            )
            messages.success(
                request,
                "Votre candidature a été envoyée avec succès."
            )

    elif type_offre == 'emploi':

        offre = get_object_or_404(
            OffreEmploi,
            pk=pk,
            active=True
        )

        deja_postule = Candidature.objects.filter(
            etudiant=etudiant,
            offre_emploi=offre
        ).exists()

        if deja_postule:
            messages.warning(
                request,
                "Vous avez déjà postulé à cette offre."
            )
        else:
            Candidature.objects.create(
                etudiant=etudiant,
                offre_emploi=offre
            )
            messages.success(
                request,
                "Votre candidature a été envoyée avec succès."
            )

    else:
        raise Http404("Type d'offre invalide.")

    return redirect(
        'accueil:detail_offre',
        type_offre=type_offre,
        pk=pk
    )


# ==================================================
# 8. ESPACE ETUDIANT
# ==================================================

@login_required
def mes_candidatures(request):

    etudiant = Etudiant.objects.filter(
        utilisateur=request.user
    ).first()

    if not etudiant:
        messages.error(
            request,
            "Vous devez posséder un profil étudiant."
        )
        return redirect('accueil:home')

    candidatures = Candidature.objects.filter(
        etudiant=etudiant
    ).select_related(
        'offre_stage',
        'offre_emploi',
        'offre_stage__entreprise',
        'offre_emploi__entreprise'
    ).order_by('-date_candidature')

    contexte = {
        'etudiant': etudiant,
        'candidatures': candidatures,
        'total_candidatures': candidatures.count(),
        'total_acceptees': candidatures.filter(
            statut='acceptee'
        ).count(),
        'total_en_attente': candidatures.filter(
            statut__in=['soumise', 'en_cours']
        ).count(),
        'total_refusees': candidatures.filter(
            statut='refusee'
        ).count(),
    }

    return render(
        request,
        'accueil/mes_candidatures.html',
        contexte
    )


# ==================================================
# 9. RECUPERER LE PROFIL ENTREPRISE
# ==================================================

def _entreprise_connectee(request):

    entreprise = Entreprise.objects.filter(
        utilisateur=request.user
    ).first()

    if not entreprise:
        messages.error(
            request,
            "Cette fonctionnalité est réservée aux entreprises."
        )

    return entreprise


# ==================================================
# 10. CONTEXTE DU TABLEAU DE BORD ENTREPRISE
# ==================================================

def _contexte_tableau_entreprise(entreprise):

    offres_stage = OffreStage.objects.filter(
        entreprise=entreprise
    ).order_by('-date_publication')

    offres_emploi = OffreEmploi.objects.filter(
        entreprise=entreprise
    ).order_by('-date_publication')

    candidatures = Candidature.objects.filter(
        Q(offre_stage__entreprise=entreprise) |
        Q(offre_emploi__entreprise=entreprise)
    ).select_related(
        'etudiant',
        'offre_stage',
        'offre_emploi'
    ).order_by('-date_candidature')

    total_stages = offres_stage.count()
    total_emplois = offres_emploi.count()

    return {
        'entreprise': entreprise,
        'offres_stage': offres_stage,
        'offres_emploi': offres_emploi,
        'candidatures': candidatures,

        'total_stages': total_stages,
        'total_emplois': total_emplois,
        'total_offres': total_stages + total_emplois,

        'total_candidatures': candidatures.count(),
        'total_soumises': candidatures.filter(
            statut='soumise'
        ).count(),
        'total_en_cours': candidatures.filter(
            statut='en_cours'
        ).count(),
        'total_acceptees': candidatures.filter(
            statut='acceptee'
        ).count(),
        'total_refusees': candidatures.filter(
            statut='refusee'
        ).count(),
    }


# ==================================================
# 11. TABLEAU DE BORD ENTREPRISE
# ==================================================

@login_required
def tableau_entreprise(request):

    entreprise = _entreprise_connectee(request)

    if entreprise is None:
        return redirect('accueil:home')

    contexte = _contexte_tableau_entreprise(entreprise)

    return render(
        request,
        'accueil/tableau_entreprise.html',
        contexte
    )


# ==================================================
# 12. PUBLIER UNE OFFRE
# ==================================================

@login_required
def publier_offre(request):

    entreprise = _entreprise_connectee(request)

    if entreprise is None:
        return redirect('accueil:home')

    type_offre = request.GET.get(
        'type',
        request.POST.get('type_offre', 'stage')
    )

    if type_offre not in ['stage', 'emploi']:
        type_offre = 'stage'

    if type_offre == 'stage':
        FormulaireOffre = OffreStageForm
    else:
        FormulaireOffre = OffreEmploiForm

    if request.method == 'POST':

        formulaire = FormulaireOffre(request.POST)

        if formulaire.is_valid():

            offre = formulaire.save(commit=False)
            offre.entreprise = entreprise
            offre.save()

            messages.success(
                request,
                "Votre offre a été publiée avec succès."
            )

            return redirect('accueil:tableau_entreprise')

    else:
        formulaire = FormulaireOffre()

    contexte = _contexte_tableau_entreprise(entreprise)
    contexte.update({
        'formulaire_offre': formulaire,
        'type_offre_form': type_offre,
        'mode_formulaire': 'creation',
    })

    return render(
        request,
        'accueil/tableau_entreprise.html',
        contexte
    )


# ==================================================
# 13. MODIFIER UNE OFFRE
# ==================================================

@login_required
def modifier_offre(request, type_offre, pk):

    entreprise = _entreprise_connectee(request)

    if entreprise is None:
        return redirect('accueil:home')

    if type_offre == 'stage':

        offre = get_object_or_404(
            OffreStage,
            pk=pk,
            entreprise=entreprise
        )
        FormulaireOffre = OffreStageForm

    elif type_offre == 'emploi':

        offre = get_object_or_404(
            OffreEmploi,
            pk=pk,
            entreprise=entreprise
        )
        FormulaireOffre = OffreEmploiForm

    else:
        raise Http404("Type d'offre invalide.")

    if request.method == 'POST':

        formulaire = FormulaireOffre(
            request.POST,
            instance=offre
        )

        if formulaire.is_valid():

            formulaire.save()

            messages.success(
                request,
                "Votre offre a été modifiée avec succès."
            )

            return redirect('accueil:tableau_entreprise')

    else:
        formulaire = FormulaireOffre(instance=offre)

    contexte = _contexte_tableau_entreprise(entreprise)
    contexte.update({
        'formulaire_offre': formulaire,
        'type_offre_form': type_offre,
        'mode_formulaire': 'modification',
        'offre_a_modifier': offre,
    })

    return render(
        request,
        'accueil/tableau_entreprise.html',
        contexte
    )


# ==================================================
# 14. SUPPRIMER OU DESACTIVER UNE OFFRE
# ==================================================

@login_required
@require_POST
def supprimer_offre(request, type_offre, pk):

    entreprise = _entreprise_connectee(request)

    if entreprise is None:
        return redirect('accueil:home')

    if type_offre == 'stage':

        offre = get_object_or_404(
            OffreStage,
            pk=pk,
            entreprise=entreprise
        )

    elif type_offre == 'emploi':

        offre = get_object_or_404(
            OffreEmploi,
            pk=pk,
            entreprise=entreprise
        )

    else:
        raise Http404("Type d'offre invalide.")

    if offre.candidatures.exists():

        offre.active = False
        offre.save(update_fields=['active'])

        messages.success(
            request,
            "L'offre a été désactivée car elle possède des candidatures."
        )

    else:

        offre.delete()

        messages.success(
            request,
            "L'offre a été supprimée avec succès."
        )

    return redirect('accueil:tableau_entreprise')


# ==================================================
# 15. CHANGER LE STATUT D'UNE CANDIDATURE
# ==================================================

@login_required
@require_POST
def changer_statut_candidature(request, pk):

    entreprise = _entreprise_connectee(request)

    if entreprise is None:
        return redirect('accueil:home')

    candidature = get_object_or_404(
        Candidature.objects.filter(
            Q(offre_stage__entreprise=entreprise) |
            Q(offre_emploi__entreprise=entreprise)
        ),
        pk=pk
    )

    nouveau_statut = request.POST.get('statut')

    statuts_autorises = [
        'en_cours',
        'acceptee',
        'refusee',
    ]

    if nouveau_statut not in statuts_autorises:
        messages.error(
            request,
            "Le statut demandé est invalide."
        )
        return redirect('accueil:tableau_entreprise')

    candidature.statut = nouveau_statut
    candidature.save(update_fields=['statut'])

    messages.success(
        request,
        "Le statut de la candidature a été modifié."
    )

    return redirect('accueil:tableau_entreprise')


# ==================================================
# 16. DETAIL DU PROFIL CANDIDAT
# ==================================================

@login_required
def detail_candidat(request, pk):

    entreprise = _entreprise_connectee(request)

    if entreprise is None:
        return redirect('accueil:home')

    candidature = get_object_or_404(
        Candidature.objects.filter(
            Q(offre_stage__entreprise=entreprise) |
            Q(offre_emploi__entreprise=entreprise)
        ).select_related(
            'etudiant',
            'offre_stage',
            'offre_emploi'
        ),
        pk=pk
    )

    etudiant = candidature.etudiant

    if candidature.offre_stage:
        offre = candidature.offre_stage
        type_offre = "Stage"
    else:
        offre = candidature.offre_emploi
        type_offre = "Emploi"

    contexte = {
        'etudiant': etudiant,
        'candidature': candidature,
        'offre': offre,
        'type_offre': type_offre,
    }

    return render(
        request,
        'accueil/detail_candidat.html',
        contexte
    )
