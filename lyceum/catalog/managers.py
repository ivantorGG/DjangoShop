__all__ = ()

import random

import django.db.models
import django.utils.timezone

import catalog.models
import core.managers


class ItemsManager(core.managers.PublishedManager):
    def friday(self):
        uploaded = catalog.models.Item.uploaded.field.name
        return (
            self.published(updated__week_day=6)
            .filter()
            .order_by(f'-{uploaded}')
        )

    def new(self):
        items_ids = tuple(
            self.published()
            .filter(
                created_gte=django.utils.timezone.localdate()
                - django.utils.timezone.timedelta(days=7),
            )
            .values_list('id', flat=True),
        )

        try:
            sec_random = random.SystemRandom()
            selected = sec_random.sample(items_ids, 5)
        except ValueError:
            selected = items_ids

        return self.get_queryset().filter(pk__in=selected)

    def unverified(self):
        uploaded = catalog.models.Item.uploaded.field.name
        return (
            self.published().filter(
                created_gte=django.db.models.F(
                    uploaded,
                )
                - django.utils.timezone.timedelta(seconds=1),
                created_lte=django.db.models.F(
                    uploaded,
                )
                + django.utils.timezone.timedelta(seconds=1),
            ),
        )

    def on_main(self):
        return (
            self.published()
            .filter(is_on_main=True)
            .order_by(catalog.models.Item.name.field.name)
        )

    def published(self):
        cat_name = catalog.models.Category.name.field.name

        item_cat_name = catalog.models.Item.category.field.name
        item_main_img_name = catalog.models.Item.main_image.related.name
        item_name = catalog.models.Item.name.field.name
        item_tags_name = catalog.models.Item.tags.field.name
        item_text = catalog.models.Item.text.field.name

        tag_name = catalog.models.Tag.name.field.name
        tags_published = catalog.models.Tag.objects.published()
        tag_qs = tags_published.only(tag_name)

        qs = super().published().filter(category__is_published=True)
        qs = qs.select_related(
            item_cat_name,
            item_main_img_name,
        )
        qs = qs.prefetch_related(
            django.db.models.Prefetch(item_tags_name, tag_qs),
        )
        qs = qs.order_by(
            item_cat_name + '__' + cat_name,
            item_name,
        )

        return qs.only(
            item_name,
            item_text,
            item_main_img_name,
            item_cat_name + '__' + cat_name,
            item_tags_name + '__' + tag_name,
        )

    def published_with_images(self):
        images_qs = catalog.models.ItemImage.objects.only(
            catalog.models.ItemImage.image.field.name,
            catalog.models.ItemImage.item_id.field.name,
        )
        return self.published().prefetch_related(
            django.db.models.Prefetch(
                catalog.models.Item.images.field.related_query_name(),
                images_qs,
            ),
        )


class CategoryManager(django.db.models.Manager):
    def published_with_published_items(self):
        item_qs = catalog.models.Item.objects.published()
        return (
            self.get_queryset()
            .filter(is_published=True, items__is_published=True)
            .prefetch_related(
                django.db.models.Prefetch('items', item_qs),
            )
            .only('name')
        )
