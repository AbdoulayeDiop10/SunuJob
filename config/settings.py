
"""
Django settings for SunuJob project.
"""

from pathlib import Path

# ==================================================
# CONFIGURATION DU PROJET
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

# Conserve ici ta véritable clé secrète Django.
# Ne la partage jamais publiquement.
SECRET_KEY = 'REMPLACE_PAR_TA_CLE_SECRETE_EXISTANTE'

DEBUG = True

ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
]


# ==================================================
# APPLICATIONS
# ==================================================

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'accueil',
]


# ==================================================
# MIDDLEWARE
# ==================================================

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ==================================================
# CONFIGURATION CSRF ET COOKIES
# ==================================================

CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False

CSRF_COOKIE_HTTPONLY = False
CSRF_USE_SESSIONS = False

# Important :
# Ne pas définir SESSION_COOKIE_DOMAIN.
# Les cookies restent ainsi propres à chaque hôte.


# ==================================================
# AUTHENTIFICATION
# ==================================================

LOGIN_URL = 'accueil:connexion'

LOGIN_REDIRECT_URL = 'accueil:home'

LOGOUT_REDIRECT_URL = 'accueil:home'


# ==================================================
# URLS
# ==================================================

ROOT_URLCONF = 'config.urls'

WSGI_APPLICATION = 'config.wsgi.application'


# ==================================================
# TEMPLATES
# ==================================================

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# ==================================================
# BASE DE DONNÉES SQLITE
# ==================================================

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# ==================================================
# VALIDATION DES MOTS DE PASSE
# ==================================================

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ==================================================
# LANGUE ET FUSEAU HORAIRE
# ==================================================

LANGUAGE_CODE = 'fr-fr'

TIME_ZONE = 'Africa/Dakar'

USE_I18N = True

USE_TZ = True


# ==================================================
# FICHIERS STATIQUES
# ==================================================

STATIC_URL = 'static/'


# ==================================================
# CONFIGURATION DES E-MAILS
# ==================================================

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'


# ==================================================
# CONFIGURATION PAR DÉFAUT DES MODÈLES
# ==================================================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
