__all__ = ()


import django.contrib.admin
import django.contrib.auth.admin
import django.contrib.auth.forms
import django.contrib.auth.models

import users.models


class ProfileInlined(django.contrib.admin.TabularInline):
    model = users.models.Profile
    can_delete = False
    readonly_fields = ('image', 'coffee_count')


class UserChangeForm(django.contrib.auth.forms.UserChangeForm):
    class Meta(django.contrib.auth.forms.UserChangeForm.Meta):
        model = users.models.User
        fields = django.contrib.auth.forms.UserChangeForm.Meta.fields


class UserAdmin(django.contrib.auth.admin.UserAdmin):
    form = UserChangeForm
    inlines = (ProfileInlined,)


django.contrib.admin.site.unregister(
    django.contrib.auth.models.User,
)
django.contrib.admin.site.register(
    django.contrib.auth.models.User,
    UserAdmin,
)
