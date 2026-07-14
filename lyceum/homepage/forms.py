__all__ = ()

import django.forms
from django.utils.translation import gettext as _


class EchoForm(django.forms.Form):
    text = django.forms.CharField(
        label=_('Message'),
        widget=django.forms.Textarea(attrs={'class': 'form-control'}),
    )
