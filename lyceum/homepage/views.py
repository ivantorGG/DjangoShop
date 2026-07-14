__all__ = ()


import http

import django.http
import django.shortcuts
import django.views.decorators.http

import catalog.models
import homepage.forms


def coffee(request):
    if request.user.is_authenticated:
        profile = request.user.profile
        profile.coffee_count += 1
        profile.save(update_fields=['coffee_count'])

    return django.http.HttpResponse(
        'Я чайник',
        status=http.HTTPStatus.IM_A_TEAPOT,
    )


@django.views.decorators.http.require_safe
def echo(request):
    template = 'homepage/echo.html'
    form = homepage.forms.EchoForm()
    context = {
        'form': form,
    }

    return django.shortcuts.render(request, template, context)


@django.views.decorators.http.require_POST
def echo_submit(request):
    form = homepage.forms.EchoForm(request.POST)
    if form.is_valid():
        return django.http.HttpResponse(
            form.cleaned_data['text'],
            status=http.HTTPStatus.OK,
        )

    return django.http.HttpResponse('', status=http.HTTPStatus.BAD_REQUEST)


def home(request):
    template = 'homepage/main.html'
    context = {
        'items': catalog.models.Item.objects.on_main(),
    }

    return django.shortcuts.render(request, template, context)
