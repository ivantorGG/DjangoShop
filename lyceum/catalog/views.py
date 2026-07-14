__all__ = ()

import http

import django.http
import django.views.decorators.http


@django.views.decorators.http.require_safe
def item_list(request):
    return django.http.HttpResponse(
        'Список элементов',
        status=http.HTTPStatus.OK,
    )


@django.views.decorators.http.require_safe
def item_list_friday(request):
    return django.http.HttpResponse(
        'Список элементов',
        status=http.HTTPStatus.OK,
    )


@django.views.decorators.http.require_safe
def item_list_new(request):
    return django.http.HttpResponse(
        'Список элементов',
        status=http.HTTPStatus.OK,
    )


@django.views.decorators.http.require_safe
def item_list_unverified(request):
    return django.http.HttpResponse(
        'Список элементов',
        status=http.HTTPStatus.OK,
    )


@django.views.decorators.http.require_safe
def item_detail(request, pk):
    return django.http.HttpResponse(
        'Подробно элемент',
        status=http.HTTPStatus.OK,
    )
