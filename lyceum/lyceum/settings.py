__all__ = ()


import os
import pathlib

import django.urls
from django.utils.translation import gettext_lazy as _
import django_cleanup.signals
import dotenv

import catalog.signals

dotenv.load_dotenv()

TRUE_VALUES = {'y', 'yes', 't', 'true', 'on', '1'}
ALLOW_REVERSE_TRUE_VALUES = {'', 'y', 'yes', 't', 'true', 'on', '1'}

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = pathlib.Path(__file__).resolve().parent.parent

ALLOW_REVERSE = (
    os.getenv('DJANGO_ALLOW_REVERSE', '').lower() in ALLOW_REVERSE_TRUE_VALUES
)

ALLOWED_HOSTS = os.getenv('DJANGO_ALLOWED_HOSTS', '*').split(',')

DEBUG = os.getenv('DJANGO_DEBUG', 'false').lower() in TRUE_VALUES

DEFAULT_USER_IS_ACTIVE = (
    os.getenv('DJANGO_DEFAULT_USER_IS_ACTIVE', DEBUG) in TRUE_VALUES
)

SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'not_so_secret')

SENDER_MAIL = os.getenv('DJANGO_MAIL', 'not_so_secret@email.com')


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django_ckeditor_5',
    'sorl.thumbnail',
    'about.apps.AboutConfig',
    'catalog.apps.CatalogConfig',
    'core.apps.CoreConfig',
    'feedback.apps.FeedbackConfig',
    'homepage.apps.HomepageConfig',
    'users.apps.UsersConfig',
    'django_cleanup.apps.CleanupConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'lyceum.middleware.ReverseRussianWordsMiddleware',
]

ROOT_URLCONF = 'lyceum.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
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

WSGI_APPLICATION = 'lyceum.wsgi.application'


# Database

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    },
}


# Password validation

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': (
            'django.contrib.auth.password_validation'
            '.UserAttributeSimilarityValidator'
        ),
    },
    {
        'NAME': (
            'django.contrib.auth.password_validation.MinimumLengthValidator'
        ),
    },
    {
        'NAME': (
            'django.contrib.auth.password_validation'
            '.CommonPasswordValidator'
        ),
    },
    {
        'NAME': (
            'django.contrib.auth.password_validation'
            '.NumericPasswordValidator'
        ),
    },
]


# Internationalization

TIME_ZONE = 'UTC'

USE_TZ = False


# CKEditor 5 settings

CKEDITOR_5_CUSTOM_CSS = 'css/ckeditor5_admin_dark_mode_fix.css'
CKEDITOR_5_CONFIGS = {
    'default': {
        'language': 'ru',
        'toolbar': [
            'heading',
            '|',
            'bold',
            'italic',
            'underline',
            'link',
            '|',
            'bulletedList',
            'numberedList',
            'blockQuote',
            '|',
            'insertTable',
            '|',
            'alignment',
            '|',
            'undo',
            'redo',
        ],
        'alignment': {'options': ['left', 'center', 'right', 'justify']},
    },
}


# Default primary key field type

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Django Cleanup settings

django_cleanup.signals.cleanup_pre_delete.connect(catalog.signals.sorl_delete)


# Email

EMAIL_BACKEND = 'django.core.mail.backends.filebased.EmailBackend'
EMAIL_FILE_PATH = BASE_DIR / 'send_mail/'

# Localisation

LANGUAGES = [
    ('en', _('English')),
    ('ru', _('Russian')),
]
LOCALE_PATHS = (BASE_DIR / 'locale',)
LANGUAGE_CODE = 'ru-RU'
USE_I18N = True


# Auth

LOGIN_URL = LOGOUT_REDIRECT_URL = django.urls.reverse_lazy('users:login')
LOGIN_REDIRECT_URL = django.urls.reverse_lazy('users:profile')


# Static

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'static/'

STATICFILES_DIRS = [
    BASE_DIR / 'static_dev/',
]


# Media

MEDIA_ROOT = BASE_DIR / 'media/'
MEDIA_URL = '/media/'

if DEBUG:
    INSTALLED_APPS.extend(
        [
            'debug_toolbar',
            'django_extensions',
        ],
    )

    INTERNAL_IPS = [
        '127.0.0.1',
    ]

    MIDDLEWARE.insert(0, 'debug_toolbar.middleware.DebugToolbarMiddleware')
