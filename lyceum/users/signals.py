__all__ = ()


import django.contrib.auth
import django.db.models.signals
import django.dispatch

import users.models


@django.dispatch.receiver(
    django.db.models.signals.post_save,
    sender=django.contrib.auth.get_user_model(),
)
def create_profile_for_superuser(sender, instance, created, *args, **kwargs):
    if created and instance.is_superuser:
        users.models.Profile.objects.create(
            user=instance,
        )


def p():
    pass
