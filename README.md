# SunuJob – Plateforme de gestion des stages et des offres d'emploi

## 1. Présentation du projet

**SunuJob** est une plateforme web développée avec Python et Django. Elle a pour objectif de faciliter la recherche de stages et d'emplois, ainsi que la mise en relation entre les candidats et les entreprises.

La plateforme permet aux étudiants et aux chercheurs d'emploi de consulter les offres disponibles et de déposer leurs candidatures. Elle permet également aux entreprises de publier des offres et de gérer les candidatures reçues.

## 2. Objectifs du projet

- Faciliter l'accès aux offres de stages et d'emplois.
- Permettre aux étudiants de créer un compte et un profil.
- Permettre aux entreprises de publier des offres.
- Simplifier la gestion des candidatures.
- Améliorer la communication entre candidats et recruteurs.

## 3. Technologies utilisées

- **Langage :** Python
- **Framework :** Django
- **Frontend :** HTML5, CSS3 et JavaScript
- **Base de données :** SQLite
- **Éditeur de code :** Visual Studio Code
- **Outils :** Git et PowerShell

## 4. Fonctionnalités principales

### Espace candidat
- Inscription et connexion.
- Consultation des offres de stages et d'emplois.
- Recherche d'offres.
- Consultation des détails d'une offre.
- Dépôt de candidatures.
- Gestion du profil personnel.
- Suivi des candidatures.

### Espace entreprise
- Inscription et connexion.
- Gestion du profil entreprise.
- Publication des offres de stages et d'emplois.
- Consultation des candidatures reçues.
- Gestion des candidatures.

### Espace administrateur
- Gestion des utilisateurs.
- Gestion des entreprises.
- Gestion des offres.
- Administration de la plateforme.

## 5. Prérequis

Avant d'installer le projet, il faut disposer des éléments suivants :

- Python installé sur l'ordinateur.
- Visual Studio Code.
- Pip (gestionnaire de paquets Python).
- Un navigateur web.
- Une connexion Internet pour installer les dépendances.

## 6. Installation du projet

### Étape 1 : Récupérer le projet

Télécharger ou copier le dossier du projet SunuJob sur votre ordinateur.

Ouvrir ensuite le dossier dans Visual Studio Code.

### Étape 2 : Ouvrir le terminal

Dans Visual Studio Code, ouvrir le terminal PowerShell.

Se placer dans le dossier du projet :

```powershell
cd chemin\vers\SunuJob
```

### Étape 3 : Créer l'environnement virtuel

```powershell
python -m venv venv
```

### Étape 4 : Activer l'environnement virtuel

```powershell
.\venv\Scripts\Activate.ps1
```

### Étape 5 : Installer les dépendances

Si le fichier requirements.txt existe :

```powershell
pip install -r requirements.txt
```

Sinon, installer Django :

```powershell
python -m pip install django
```

## 7. Configuration de la base de données

Vérifier la configuration du fichier settings.py.

Pour une installation locale avec SQLite, la configuration par défaut de Django peut être utilisée.

Ensuite, exécuter les migrations :

```powershell
python manage.py makemigrations
```

Puis :

```powershell
python manage.py migrate
```

Ces commandes permettent de créer et de mettre à jour les tables de la base de données.

## 8. Créer un compte administrateur

Pour accéder à l'espace d'administration Django, exécuter :

```powershell
python manage.py createsuperuser
```

Renseigner ensuite le nom d'utilisateur, l'adresse e-mail et le mot de passe.

## 9. Lancer l'application

Démarrer le serveur de développement :

```powershell
python manage.py runserver
```

Ouvrir ensuite le navigateur et accéder aux adresses suivantes :

- **Page d'accueil :** http://127.0.0.1:8000/
- **Administration :** http://127.0.0.1:8000/admin/

## 10. Exécuter les tests

Pour vérifier le fonctionnement de l'application :

```powershell
python manage.py test
```

## 11. Structure du projet

La structure générale du projet peut être organisée comme suit :

```text
SunuJob/
│
├── manage.py
├── db.sqlite3
├── requirements.txt
├── README.md
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── accueil/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── admin.py
│   ├── templates/
│   └── static/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
└── venv/
```

*Remarque : adapter cette structure aux applications et aux dossiers réellement présents dans le projet.*

## 12. Sécurité et bonnes pratiques

- Ne pas partager les mots de passe des utilisateurs.
- Ne pas publier la clé secrète Django.
- Désactiver DEBUG en production.
- Configurer correctement ALLOWED_HOSTS.
- Effectuer régulièrement des sauvegardes de la base de données.
- Ne pas publier l'environnement virtuel venv dans le dépôt Git.

## 13. Auteur et cadre du projet

**Projet :** SunuJob

**Domaine :** Informatique de gestion

**Formation :** Licence 3 Informatique de Gestion

**Établissement :** Université Cheikh Ahmadou Bamba (UCAB)

**Nature du projet :** Projet de fin de module POO Python et Django.

---

© 2026 SunuJob – Tous droits réservés.