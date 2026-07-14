__all__ = ()


import django.contrib.auth.forms
import django.forms

import users.models


class UpdateProfileForm(django.forms.ModelForm):
    class Meta:
        model = users.models.Profile
        fields = (
            users.models.Profile.birthday.field.name,
            users.models.Profile.coffee_count.field.name,
            users.models.Profile.image.field.name,
        )
        widgets = {
            users.models.Profile.birthday.field.name: django.forms.DateInput(
                attrs={'type': 'date'},
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        birthday = users.models.Profile.birthday.field.name
        coffee_count = users.models.Profile.coffee_count.field.name
        image = users.models.Profile.image.field.name

        self.fields[birthday].initial = self.instance.birthday
        self.fields[coffee_count].initial = self.instance.coffee_count
        self.fields[coffee_count].disabled = True
        self.fields[image].initial = self.instance.image

        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})


class UserCreationForm(django.contrib.auth.forms.UserCreationForm):
    class Meta(django.contrib.auth.forms.UserCreationForm.Meta):
        model = users.models.User
        fields = (
            users.models.User.email.field.name,
            users.models.User.username.field.name,
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})


class UserChangeForm(django.contrib.auth.forms.UserChangeForm):
    class Meta(django.contrib.auth.forms.UserChangeForm.Meta):
        model = users.models.User
        fields = (
            users.models.User.first_name.field.name,
            users.models.User.last_name.field.name,
            users.models.User.email.field.name,
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields.pop(users.models.User.password.field.name, None)

        first_name = users.models.User.first_name.field.name
        last_name = users.models.User.last_name.field.name
        email = users.models.User.email.field.name

        self.fields[first_name].initial = self.instance.first_name
        self.fields[last_name].initial = self.instance.last_name
        self.fields[email].initial = self.instance.email

        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})
