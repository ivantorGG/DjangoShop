__all__ = ()


import django.contrib.auth.models
import django.db.models
import sorl.thumbnail


class User(django.contrib.auth.models.User):
    class Meta:
        proxy = True


class Profile(django.db.models.Model):
    def avatar_path(self, filename):
        pk = self.user_id or 'tmp'
        return f'users/{pk}_{filename}'

    birthday = django.db.models.DateField(
        'дата рождения',
        blank=True,
        null=True,
    )
    coffee_count = django.db.models.PositiveIntegerField(
        'кол-во кофе',
        default=0,
        help_text='Сколько раз вы перешли на /coffee',
    )
    image = django.db.models.ImageField(
        'аватарка',
        blank=True,
        null=True,
        upload_to=avatar_path,
    )
    user = django.db.models.OneToOneField(
        django.contrib.auth.models.User,
        on_delete=django.db.models.CASCADE,
        related_name='profile',
        related_query_name='profile',
    )

    class Meta:
        verbose_name = 'профиль'
        verbose_name_plural = 'профили'

    def get_image_300x300(self):
        if self.image:
            return sorl.thumbnail.get_thumbnail(
                self.image,
                '300x300',
                crop='center',
                quality=51,
            )

        return None
