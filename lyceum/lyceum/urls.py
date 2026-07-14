import django.conf
import django.conf.urls.static
import django.contrib.admin
import django.urls

urlpatterns = [
    django.urls.path(
        'download/',
        django.urls.include('download.urls'),
        name='download',
    ),
    django.urls.path(
        '',
        django.urls.include('homepage.urls'),
        name='homepage',
    ),
    django.urls.path(
        'about/',
        django.urls.include('about.urls'),
        name='about',
    ),
    django.urls.path(
        'admin/',
        django.contrib.admin.site.urls,
    ),
    django.urls.path(
        'auth/',
        django.urls.include('users.urls'),
    ),
    django.urls.path(
        'auth/',
        django.urls.include('django.contrib.auth.urls'),
    ),
    django.urls.path(
        'feedback/',
        django.urls.include('feedback.urls'),
        name='feedback',
    ),
    django.urls.path(
        'catalog/',
        django.urls.include('catalog.urls'),
        name='catalog',
    ),
    django.urls.path(
        'ckeditor5/',
        django.urls.include('django_ckeditor_5.urls'),
    ),
    django.urls.path(
        'i18n/',
        django.urls.include('django.conf.urls.i18n'),
    ),
]


if django.conf.settings.DEBUG:
    import debug_toolbar

    urlpatterns += debug_toolbar.toolbar.debug_toolbar_urls()

    urlpatterns += django.conf.urls.static.static(
        django.conf.settings.MEDIA_URL,
        document_root=django.conf.settings.MEDIA_ROOT,
    )
