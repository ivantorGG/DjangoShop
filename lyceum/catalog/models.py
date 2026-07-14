__all__ = ()

import django.contrib.admin
import django.core.validators
import django.db.models
import django.utils.safestring
import django_ckeditor_5.fields

import catalog.managers
import catalog.validators
import core.models


class Tag(core.models.PublishedCanonicalNameBaseModel):
    slug = django.db.models.SlugField(
        'слаг',
        max_length=200,
        help_text=(
            'Допуступные символы: буквы, цифры, '
            'дефис (-) и подчёркивание (_)'
        ),
        unique=True,
    )

    class Meta:
        verbose_name = 'тег'
        verbose_name_plural = 'теги'


class Category(core.models.PublishedCanonicalNameBaseModel):
    objects = catalog.managers.CategoryManager()

    slug = django.db.models.SlugField(
        'слаг',
        max_length=200,
        help_text=(
            'Допуступные символы: буквы, цифры,'
            'дефис (-) и подчёркивание (_)'
        ),
        unique=True,
    )
    weight = django.db.models.PositiveSmallIntegerField(
        'вес',
        default=100,
        validators=[
            django.core.validators.MinValueValidator(
                1,
                message='Вес категории должен быть от 1 до 32767',
            ),
            django.core.validators.MaxValueValidator(
                32767,
                message='Вес категории должен быть от 1 до 32767',
            ),
        ],
        help_text='Вес категории (от 1 до 32767)',
    )

    class Meta:
        ordering = ('weight',)
        verbose_name = 'категория'
        verbose_name_plural = 'категории'


class Item(core.models.PublishedWithNameBaseModel):
    objects = catalog.managers.ItemsManager()

    is_on_main = django.db.models.BooleanField(
        'на главной',
        default=False,
        help_text='Показывать на главной',
    )
    category = django.db.models.ForeignKey(
        Category,
        on_delete=django.db.models.CASCADE,
        verbose_name='категория',
        help_text='Выберите категорию (одну)',
        related_query_name='items',
    )
    created = django.db.models.DateTimeField(
        'дата создания',
        auto_now_add=True,
    )
    tags = django.db.models.ManyToManyField(
        Tag,
        verbose_name='теги',
        help_text='Выберите теги (один или больше)',
        related_query_name='items',
    )
    text = django_ckeditor_5.fields.CKEditor5Field(
        'описание',
        help_text='Описание должно быть больше, чем из 2x букв и содержать '
        'одно из слов: превосходно, роскошно',
        validators=[
            django.core.validators.MinLengthValidator(2),
            catalog.validators.ValidateMustContain(
                'превосходно',
                'роскошно',
            ),
        ],
    )
    updated = django.db.models.DateTimeField(
        'дата создания',
        auto_now=True,
    )

    class Meta:
        default_related_name = 'items'
        verbose_name = 'товар'
        verbose_name_plural = 'товары'

    @django.contrib.admin.display(
        description='превью',
    )
    def main_image_tmb(self):
        main_img = getattr(self, 'main_image', None)
        if main_img:
            main_img_tmb = main_img.get_image_50x50()
            if main_img_tmb:
                return django.utils.safestring.mark_safe(
                    f'<img src="{main_img_tmb.url}">',
                )

        return 'Нет изображения'

    main_image_tmb.short_description = 'превью'


class ItemMainImage(core.models.ImageBaseModel):
    item = django.db.models.OneToOneField(
        Item,
        on_delete=django.db.models.CASCADE,
        help_text='выберите главную картинку',
        blank=True,
        null=True,
        related_query_name='main_image',
    )

    class Meta:
        default_related_name = 'main_image'
        verbose_name = 'главная картинка'
        verbose_name_plural = 'главные картинки'

    def __str__(self):
        return f'Главная картинка товара {self.item.name}'


class ItemImage(core.models.ImageBaseModel):
    item = django.db.models.ForeignKey(
        Item,
        on_delete=django.db.models.CASCADE,
        help_text='выберите картинку для галереи',
        blank=True,
        null=True,
        related_query_name='images',
    )

    class Meta:
        default_related_name = 'images'
        verbose_name = 'картинка'
        verbose_name_plural = 'картинки'

    def __str__(self):
        return f'Картинка товара {self.item.name}'
