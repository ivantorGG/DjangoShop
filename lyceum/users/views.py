__all__ = ()

import http

import django.conf
import django.contrib.auth
import django.contrib.auth.decorators
import django.contrib.messages
import django.http
import django.shortcuts
import django.urls
import django.utils.timezone
from django.utils.translation import gettext_lazy as _
import django.views.decorators.http

import users.forms
import users.models


@django.views.decorators.http.require_safe
def activate(request, username):
    user = django.shortcuts.get_object_or_404(
        django.contrib.auth.get_user_model(),
        username=username,
    )
    if not django.conf.settings.DEFAULT_USER_IS_ACTIVE:
        if (
            not user.is_active
            and django.utils.timezone.now() - user.date_joined
            > django.utils.timezone.timedelta(hours=12)
        ):
            return django.http.HttpResponse(
                'Срок активации истёк.',
                status=http.HTTPStatus.OK,
            )

        user.is_active = True
        user.save()

    return django.http.HttpResponse(
        'Вы успешно активированы.',
        status=http.HTTPStatus.OK,
    )


@django.contrib.auth.decorators.login_required
def profile(request):
    user_form = users.forms.UserChangeForm(
        request.POST or None,
        instance=request.user,
    )
    profile_form = users.forms.UpdateProfileForm(
        request.POST or None,
        request.FILES or None,
        instance=request.user.profile,
    )
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }

    if (
        request.method == 'POST'
        and user_form.is_valid()
        and profile_form.is_valid()
    ):
        user_form.save()
        profile_form.save()
        django.contrib.messages.success(request, _('Changes are saved'))
        return django.shortcuts.redirect(django.urls.reverse('users:profile'))

    return django.shortcuts.render(request, 'users/profile.html', context)


@django.views.decorators.http.require_safe
def user_list(request):
    qs = django.contrib.auth.get_user_model().objects.filter(is_active=True)
    qs = qs.select_related('profile').only(
        'profile__birthday',
        'profile__coffee_count',
        'profile__image',
        'username',
    )
    context = {
        'active_users': qs,
    }

    return django.shortcuts.render(request, 'users/user_list.html', context)


@django.views.decorators.http.require_safe
def user_detail(request, pk):
    qs = django.contrib.auth.get_user_model().objects.get(pk=pk)
    context = {
        'user': qs,
    }

    return django.shortcuts.render(request, 'users/user_detail.html', context)


def signup(request):
    form = users.forms.UserCreationForm(request.POST or None)
    context = {'form': form}

    if request.method == 'POST' and form.is_valid():
        user = form.save()
        user.is_active = django.conf.settings.DEFAULT_USER_IS_ACTIVE
        user.save()
        profile = users.models.Profile.objects.create(
            user=user,
        )
        profile.save()

        activate_url = django.urls.reverse(
            'users:activate',
            kwargs={'username': user.username},
        )
        django.core.mail.send_mail(
            _('User activation'),
            _('For activation go to') + activate_url,
            django.conf.settings.SENDER_MAIL,
            [user.email],
            fail_silently=False,
        )

        return django.shortcuts.redirect('users:login')

    return django.shortcuts.render(request, 'users/signup.html', context)
