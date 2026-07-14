__all__ = ()


import django.conf
import django.db.models
import django.utils.timezone

STATUS_CHOICES = [
    ('received', 'получено'),
    ('processing', 'в обработке'),
    ('finished', 'ответ дан'),
]


class Feedback(django.db.models.Model):
    created_on = django.db.models.DateTimeField(
        'время отправки',
        default=django.utils.timezone.now,
    )
    mail = django.db.models.EmailField(
        'электронная почта',
    )
    name = django.db.models.CharField(
        'имя',
        blank=True,
    )
    status = django.db.models.CharField(
        'статус обработки',
        choices=STATUS_CHOICES,
        default='received',
    )
    text = django.db.models.TextField(
        'сообщение',
    )

    class Meta:
        ordering = ('-created_on',)
        verbose_name = 'фидбек'
        verbose_name_plural = 'фидбеки'

    def __str__(self):
        return self.mail[:35]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.original_status = self.status


class StatusLog(django.db.models.Model):
    feedback = django.db.models.ForeignKey(
        Feedback,
        on_delete=django.db.models.CASCADE,
        verbose_name='фидбек',
        related_query_name='status_logs',
    )
    status_from = django.db.models.CharField(
        'статус из',
        choices=STATUS_CHOICES,
        db_column='from',
    )
    to = django.db.models.CharField(
        'статус в',
        choices=STATUS_CHOICES,
    )
    timestamp = django.db.models.DateTimeField(
        'время лога',
        default=django.utils.timezone.now,
    )
    user = django.db.models.ForeignKey(
        django.conf.settings.AUTH_USER_MODEL,
        on_delete=django.db.models.CASCADE,
        related_name='status_log',
        verbose_name='пользователь',
    )

    class Meta:
        ordering = ('-timestamp',)
        verbose_name = 'Лог'
        verbose_name_plural = 'Логи'

    def __str__(self):
        return self.user.username[:15] + ' ' + str(self.timestamp)
