__all__ = ()


import django.contrib.admin

import catalog.models

django.contrib.admin.site.register(catalog.models.Category)
django.contrib.admin.site.register(catalog.models.Tag)


class ItemMainImageInline(django.contrib.admin.TabularInline):
    model = catalog.models.ItemMainImage
    extra = 0
    max_num = 1
    fields = ('image',)


class ItemImageInline(django.contrib.admin.TabularInline):
    model = catalog.models.ItemImage
    extra = 1
    fields = ('image',)


@django.contrib.admin.register(catalog.models.Item)
class ItemAdmin(django.contrib.admin.ModelAdmin):
    list_display = (
        catalog.models.Item.name.field.name,
        catalog.models.Item.is_published.field.name,
        catalog.models.Item.main_image_tmb,
    )
    list_editable = (catalog.models.Item.is_published.field.name,)
    list_display_links = (catalog.models.Item.name.field.name,)
    filter_horizontal = (catalog.models.Item.tags.field.name,)
    inlines = (ItemMainImageInline, ItemImageInline)
