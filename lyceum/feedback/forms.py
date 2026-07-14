__all__ = ()

import django.forms

import feedback.models


class FeedbackForm(django.forms.ModelForm):
    name = django.forms.CharField(
        label='Имя',
        required=False,
    )

    class Meta:
        model = feedback.models.Feedback
        exclude = (
            feedback.models.Feedback.created_on.field.name,
            feedback.models.Feedback.status.field.name,
        )
        mail_help_text = 'Мы не передадим её третьим котам)'
        help_texts = {
            feedback.models.Feedback.mail.field.name: mail_help_text,
        }
        widgets = {
            feedback.models.Feedback.text.field.name: django.forms.Textarea(
                attrs={'cols': 80, 'rows': 2},
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})
