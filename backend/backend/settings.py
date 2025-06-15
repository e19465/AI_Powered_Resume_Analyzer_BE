import os
import sys
from pathlib import Path
from datetime import timedelta
import dj_database_url
from django.core.management.utils import get_random_secret_key
from dotenv import load_dotenv
load_dotenv()
##############################################################################################

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Add the apps directory to the Python path
sys.path.insert(0, os.path.join(BASE_DIR, 'apps'))

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('SECRET_KEY', get_random_secret_key())
OPENROUTER_API_KEY = os.environ.get('OPENROUTER_API_KEY')
CLOUDINARY_CLOUD_NAME = os.environ.get('CLOUDINARY_CLOUD_NAME')
CLOUDINARY_API_KEY = os.environ.get('CLOUDINARY_API_KEY')
CLOUDINARY_API_SECRET = os.environ.get('CLOUDINARY_API_SECRET')

# LLM settings
LLM_BASE_URL = os.environ.get('LLM_BASE_URL')
LLM_API_KEY = os.environ.get('LLM_API_KEY')
LLM_MODEL = os.environ.get('LLM_MODEL')

# SECURITY WARNING: don't run with debug turned on in production!
# DEBUG = os.environ.get('DEBUG', 'False') == 'True'
DEBUG = False

# SECURITY WARNING: define the correct hosts in production!
ALLOWED_HOSTS = os.environ.get('APP_ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')


API_VERSION = os.environ.get('API_VERSION', 'v1')
API_PREFIX = f"api/{API_VERSION}"
BE_DOMAIN = os.environ.get('BE_DOMAIN')
DOMAIN = os.environ.get('SITE_URL')
SITE_NAME = os.environ.get('SITE_NAME', 'Resume Analyzer')
SITE_URL = os.environ.get('SITE_URL', '')
EMAIL_DOMAIN = os.environ.get('EMAIL_DOMAIN')
PRICE_PER_RESUME = float(os.environ.get('PRICE_PER_RESUME', 0))

# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    #internal apps
    'users',
    'customauth',
    'analyzer',
    'newsletter',
    'shared',
    'pricing',
    'wallet',

    # external apps
    'rest_framework', # Django REST framework
    'corsheaders', # CORS headers for cross-origin requests
    'rest_framework_simplejwt', # JWT authentication
    # 'rest_framework_simplejwt.token_blacklist', # Token blacklist for JWT
    'djoser', # Django REST framework user authentication
    'drf_spectacular', # API documentation
    'social_django', # Social authentication
    'cloudinary', # Cloudinary for image storage
]

# Google Auth2 settings
SOCIAL_AUTH_GOOGLE_OAUTH2_KEY = os.environ.get('GOOGLE_OAUTH2_KEY')
SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET = os.environ.get('GOOGLE_OAUTH2_SECRET')
SOCIAL_AUTH_GOOGLE_OAUTH2_SCOPE = [
    'https://www.googleapis.com/auth/userinfo.email',
    'https://www.googleapis.com/auth/userinfo.profile',
    'openid',
]

AUTHENTICATION_BACKENDS = [
    'social_core.backends.google.GoogleOAuth2', # Google OAuth2 authentication
    'django.contrib.auth.backends.ModelBackend', # Default authentication backend
]

# Rest framework settings
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated', # By default, all views will require authentication
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'customauth.authentication.CustomJWTAuthentication',
        # 'rest_framework_simplejwt.authentication.JWTAuthentication', # Keep this for Swagger UI authorization
    ),
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
    'EXCEPTION_HANDLER': 'utils.exceptions.custom_exception_handler',
}

# Spectacular settings
SPECTACULAR_SETTINGS = {
    'TITLE': 'Resume Analyzer API',
    'DESCRIPTION': 'API for Resume Analyzer',
    'VERSION': API_VERSION,
    'SERVE_INCLUDE_SCHEMA': False,
    'COMPONENT_SPLIT_REQUEST': True
}

# Djoser settings
DJOSER = {
    'PASSWORD_RESET_CONFIRM_URL': 'auth/reset-password/{uid}/{token}',
    'ACTIVATION_URL': 'auth/activate-account/{uid}/{token}',
    'SEND_ACTIVATION_EMAIL': True,
    'USER_CREATE_PASSWORD_RETYPE': True, # re_password field should be added and same as password
    'PASSWORD_RESET_CONFIRM_RETYPE': True, # re_new_password filed should be added and same as new_password
    'TOKEN_MODEL': None, # use default token model
    'SOCIAL_AUTH_ALLOWED_REDIRECT_URIS': os.environ.get('REDIRECT_URIS').split(','),

    "SERIALIZERS": {
        "user_create": "users.serializers.CustomUserCreateSerializer",
        "user": "users.serializers.CustomUserCreateSerializer",
        "user_create_password_retype": "users.serializers.CustomUserCreateSerializer",
    },
}



MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware', # Add this to production settings
    'corsheaders.middleware.CorsMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'backend.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            BASE_DIR  / 'templates',
        ],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]



WSGI_APPLICATION = 'backend.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',
#         'NAME': BASE_DIR / 'db.sqlite3',
#     }
# }
# Connect PostgreSQL database using Neon
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': os.environ.get('DATABASE_NAME'),
#         'USER': os.environ.get('DATABASE_USER'),
#         'PASSWORD': os.environ.get('DATABASE_PASSWORD'),
#         'HOST': os.environ.get('DATABASE_HOST'),
#         'PORT': os.environ.get('DATABASE_PORT', '5432'),
#         'OPTIONS': {'sslmode': 'require'},
#     }
# }
DATABASES = {
    'default': dj_database_url.parse(os.environ.get('DATABASE_URL', ''))
}


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators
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


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/
# in production, if we use whitenoise, we need to set STATIC_ROOT = BASE_DIR / 'staticfiles' and STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles' # Add this to production settings
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'
# If you just want compression
# STATICFILES_STORAGE = "whitenoise.storage.CompressedStaticFilesStorage"


# Add this to production settings
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    }
}

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# CORS settings
CORS_ALLOWED_ORIGINS = os.environ.get('CORS_ALLOWED_ORIGINS').split(',')
CORS_ALLOW_METHODS = (
    "DELETE",
    "GET",
    "OPTIONS",
    "PATCH",
    "POST",
    "PUT",
)
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOW_HEADERS = (
    "accept",
    "authorization",
    "content-type",
    "user-agent",
    "x-csrftoken",
    "x-requested-with",
)

# Session settings
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_SAMESITE = 'None'  # 'None' if cross-origin OAuth
SESSION_COOKIE_HTTPONLY = True

CSRF_COOKIE_SECURE = True
CSRF_TRUSTED_ORIGINS = os.environ.get('CSRF_TRUSTED_ORIGINS').split(',')

SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# JWT settings
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=10),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": False,
    "BLACKLIST_AFTER_ROTATION": False,
    "UPDATE_LAST_LOGIN": True,

     # JWT Cookie
    "AUTH_ACCESS_COOKIE_LIFETIME": timedelta(minutes=5).total_seconds(),
    "AUTH_REFRESH_COOKIE_LIFETIME": timedelta(days=7).total_seconds(),
    "AUTH_ACCESS_COOKIE_NAME": "access",
    "AUTH_REFRESH_COOKIE_NAME": "refresh",
    "AUTH_COOKIE_SAMESITE": "None",
    "AUTH_COOKIE_SECURE": True,
    "AUTH_COOKIE_HTTP_ONLY": True,
    "AUTH_COOKIE_PATH": "/",


    "ALGORITHM": "HS256",
    "SIGNING_KEY": SECRET_KEY,
    "VERIFYING_KEY": "",
    "AUDIENCE": None,
    "ISSUER": None,
    "JSON_ENCODER": None,
    "JWK_URL": None,
    "LEEWAY": 0,

    "AUTH_HEADER_TYPES": ("Bearer",),
    "AUTH_HEADER_NAME": "HTTP_AUTHORIZATION",
    "USER_ID_FIELD": "id",
    "USER_ID_CLAIM": "user_id",
    "USER_AUTHENTICATION_RULE": "rest_framework_simplejwt.authentication.default_user_authentication_rule",

    "AUTH_TOKEN_CLASSES": ("rest_framework_simplejwt.tokens.AccessToken",),
    "TOKEN_TYPE_CLAIM": "token_type",
    "TOKEN_USER_CLASS": "rest_framework_simplejwt.models.TokenUser",

    "JTI_CLAIM": "jti",

    "SLIDING_TOKEN_REFRESH_EXP_CLAIM": "refresh_exp",
    "SLIDING_TOKEN_LIFETIME": timedelta(minutes=5),
    "SLIDING_TOKEN_REFRESH_LIFETIME": timedelta(days=1),

    "TOKEN_OBTAIN_SERIALIZER": "rest_framework_simplejwt.serializers.TokenObtainPairSerializer",
    "TOKEN_REFRESH_SERIALIZER": "rest_framework_simplejwt.serializers.TokenRefreshSerializer",
    "TOKEN_VERIFY_SERIALIZER": "rest_framework_simplejwt.serializers.TokenVerifySerializer",
    "TOKEN_BLACKLIST_SERIALIZER": "rest_framework_simplejwt.serializers.TokenBlacklistSerializer",
    "SLIDING_TOKEN_OBTAIN_SERIALIZER": "rest_framework_simplejwt.serializers.TokenObtainSlidingSerializer",
    "SLIDING_TOKEN_REFRESH_SERIALIZER": "rest_framework_simplejwt.serializers.TokenRefreshSlidingSerializer",
}



AUTH_USER_MODEL = 'users.UserAccount' # Custom user model




# Email settings
EMAIL_BACKEND = 'django_ses.SESBackend'
DEFAULT_FROM_EMAIL = os.environ.get('AWS_SES_FROM_EMAIL')
AWS_SES_REGION_NAME = os.environ.get('AWS_SES_REGION_NAME')
AWS_SES_REGION_ENDPOINT = f'email.{AWS_SES_REGION_NAME}.amazonaws.com'
AWS_SES_ACCESS_KEY_ID = os.environ.get('AWS_SES_ACCESS_KEY_ID')
AWS_SES_SECRET_ACCESS_KEY = os.environ.get('AWS_SES_SECRET_ACCESS_KEY')
AWS_SES_FROM_EMAIL = os.environ.get('AWS_SES_FROM_EMAIL')
USE_SES_V2 = True




# user credits | Plans
FREE_CREDITS_REGISTRATION = int(os.environ.get('FREE_CREDITS_REGISTRATION', 0))
DOLLAR_TO_CREDITS_RATE = float(os.environ.get('DOLLAR_TO_CREDITS_RATE', 0))
FREE_TIER_MONTHLY_ANALYSES = int(os.environ.get('FREE_TIER_MONTHLY_ANALYSES', 0))
PRO_TIER_MONTHLY_ANALYSES = int(os.environ.get('PRO_TIER_MONTHLY_ANALYSES', 0))
ENTERPRISE_TIER_MONTHLY_ANALYSES = int(os.environ.get('ENTERPRISE_TIER_MONTHLY_ANALYSES', 0))
FREE_TIER_MONTHLY_PRICE = float(os.environ.get('FREE_TIER_MONTHLY_PRICE', 0))
PRO_TIER_MONTHLY_PRICE = float(os.environ.get('PRO_TIER_MONTHLY_PRICE', 0))
ENTERPRISE_TIER_MONTHLY_PRICE = float(os.environ.get('ENTERPRISE_TIER_MONTHLY_PRICE', 0))
FREE_PLAN_NAME = 'FREE'
PRO_PLAN_NAME = 'PRO'
ENTERPRISE_PLAN_NAME = 'ENTERPRISE'
MAX_FILES_FREE = int(os.environ.get('MAX_FILES_FREE', 0))
MAX_FILES_PRO = int(os.environ.get('MAX_FILES_PRO', 0))
MAX_FILES_ENTERPRISE = int(os.environ.get('MAX_FILES_ENTERPRISE', 0))

#AWS S3 settings
AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID')
AWS_SECRET_ACCESS_KEY = os.environ.get('AWS_SECRET_ACCESS_KEY')
AWS_DEFAULT_REGION = os.environ.get('AWS_DEFAULT_REGION')
AWS_URL = os.environ.get('AWS_URL')
BUCKET_NAME = os.environ.get('BUCKET_NAME')
MAIN_PROJECT_BUCKET_FOLDER_NAME = os.environ.get('MAIN_PROJECT_BUCKET_FOLDER_NAME')