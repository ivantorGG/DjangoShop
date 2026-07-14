__all__ = ()

import django.apps
from django.utils.translation import gettext_lazy as _


class UsersConfig(django.apps.AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'
    verbose_name = _('Users')

    def ready(self):
        super().ready()
        import users.signals

        # лмс жалуется что users.signals не использую
        users.signals.p()  # поэтому пришлось
