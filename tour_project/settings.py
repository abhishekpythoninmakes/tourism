"""
Django settings for tour_project project.
"""

from pathlib import Path
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-your-secret-key-here-change-in-production'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['*']

# Application definition
INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django_countries',
    'tour_app',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'tour_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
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

WSGI_APPLICATION = 'tour_project.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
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
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

JAZZMIN_SETTINGS = {
    # Title and Branding
    "site_title": "Tour Management System",
    "site_header": "Tour Management Admin",
    "site_brand": "TourAdmin",
    "site_logo": "admin/img/tour-logo.png",
    "login_logo": "admin/img/tour-logo.png",
    "login_logo_dark": "admin/img/tour-logo-dark.png",
    "site_logo_classes": "img-circle elevation-3",
    "site_icon": "fas fa-map-marked-alt",
    
    # Welcome and Copyright
    "welcome_sign": "Welcome to Tour Management System",
    "copyright": "Tour Management Ltd © 2024",
    
    # User avatar
    "user_avatar": None,
    
    ############
    # Top Menu #
    ############
    "topmenu_links": [
        # Url that gets reversed (Permissions can be added)
        {"name": "Dashboard", "url": "admin:index", "permissions": ["auth.view_user"]},
        
        # Site Management
        {"name": "Site Settings", "url": "admin:tour_app_sitesettings_changelist", 
         "permissions": ["tour_app.view_sitesettings"]},
        
        # Tour Management
        {"name": "Tour Packages", "url": "admin:tour_app_tourpackage_changelist", 
         "permissions": ["tour_app.view_tourpackage"]},
        {"name": "Destinations", "url": "admin:tour_app_destination_changelist", 
         "permissions": ["tour_app.view_destination"]},
        {"name": "Timelines", "url": "admin:tour_app_packagetimeline_changelist", 
         "permissions": ["tour_app.view_packagetimeline"]},
        
        # Customer Management
        {"name": "Enquiries", "url": "admin:tour_app_contactenquiry_changelist", 
         "permissions": ["tour_app.view_contactenquiry"]},
        
        # External links
        {"name": "Support", "url": "https://github.com/farridav/django-jazzmin/issues", 
         "new_window": True},
    ],

    #############
    # User Menu #
    #############
    "usermenu_links": [
        {"name": "Support", "url": "https://github.com/farridav/django-jazzmin/issues", 
         "new_window": True},
        {"model": "auth.user"}
    ],

    #############
    # Side Menu #
    #############
    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": [],
    
    # Reorder apps (put tour_app first)
    "order_with_respect_to": ["tour_app", "auth"],
    
    # Custom app and model ordering
    "custom_links": {
        "tour_app": [{
            "name": "Quick Actions", 
            "url": "admin:index", 
            "icon": "fas fa-tachometer-alt",
            "permissions": ["tour_app.view_tourpackage"]
        }]
    },

    #############
    # UI Tweaks #
    #############
    "related_modal_active": False,
    "custom_css": "admin/css/custom_admin.css",
    "custom_js": "admin/js/custom_admin.js",
    "use_google_fonts_cdn": True,
    "show_ui_builder": False,

    ###############
    # Change view #
    ###############
    "changeform_format": "horizontal_tabs",
    "changeform_format_overrides": {
        "auth.user": "collapsible", 
        "auth.group": "vertical_tabs",
        "tour_app.sitesettings": "horizontal_tabs",
        "tour_app.tourpackage": "horizontal_tabs",
        "tour_app.contactenquiry": "horizontal_tabs",
    },

    # Add a language dropdown into the admin
    "language_chooser": False,
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-dark",
    "accent": "accent-navy",
    "navbar": "navbar-dark navbar-expand",
    "no_navbar_border": True,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,
    "sidebar": "sidebar-dark-navy",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": True,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    "theme": "default",
    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-outline-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success"
    },
    "actions_sticky_top": True
}

JAZZMIN_SETTINGS["icons"] = {
    # Auth models
    "auth": "fas fa-users-cog",
    "auth.user": "fas fa-user",
    "auth.Group": "fas fa-users",
    
    # Tour app models
    "tour_app": "fas fa-map-marked-alt",
    "tour_app.SiteSettings": "fas fa-cogs",
    "tour_app.TourPackage": "fas fa-suitcase-rolling",
    "tour_app.PackageTimeline": "fas fa-route",
    "tour_app.ContactEnquiry": "fas fa-envelope-open-text",
    "tour_app.Destination": "fas fa-map-marker-alt",
    
    # Additional icons for actions
    "add": "fas fa-plus",
    "edit": "fas fa-edit",
    "delete": "fas fa-trash",
    "view": "fas fa-eye",
    "export": "fas fa-download",
    "import": "fas fa-upload",
}
