import django.urls

import catalog.views

app_name = 'catalog'

urlpatterns = [
    django.urls.path(
        '',
        catalog.views.item_list,
        name='item_list',
    ),
    django.urls.path(
        '',
        catalog.views.item_list_friday,
        name='friday',
    ),
    django.urls.path(
        '',
        catalog.views.item_list_new,
        name='new',
    ),
    django.urls.path(
        '',
        catalog.views.item_list_unverified,
        name='unverified',
    ),
    django.urls.path(
        '<int:pk>/',
        catalog.views.item_detail,
        name='item_detail',
    ),
]
