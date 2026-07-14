__all__ = ()


import django.shortcuts
import django.views.decorators.http


@django.views.decorators.http.require_safe
def about(request):
    template = 'about/about.html'
    return django.shortcuts.render(request, template)
