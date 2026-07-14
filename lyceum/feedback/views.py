__all__ = ()

import django.conf
import django.contrib.messages
import django.core.mail
import django.shortcuts
from django.utils.translation import gettext_lazy as _

from feedback.forms import FeedbackForm


def feedback(request):
    form = FeedbackForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        text = form.cleaned_data['text']
        user_mail = form.cleaned_data['mail']

        form.save()

        django.core.mail.send_mail(
            _('Feedback'),
            text,
            django.conf.settings.SENDER_MAIL,
            [user_mail],
            fail_silently=False,
        )

        django.contrib.messages.success(
            request,
            _('Forms sent.'),
        )

        return django.shortcuts.redirect('feedback:feedback')

    return django.shortcuts.render(
        request,
        'feedback/feedback.html',
        {'form': form},
    )
