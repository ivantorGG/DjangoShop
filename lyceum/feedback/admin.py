__all__ = ()


import django.contrib.admin

import feedback.models

django.contrib.admin.site.register(feedback.models.StatusLog)


@django.contrib.admin.register(feedback.models.Feedback)
class FeedBackAdmin(django.contrib.admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        if 'status' in form.changed_data:
            feedback.models.StatusLog.objects.create(
                feedback=obj,
                status_from=form.initial['status'],
                to=form.cleaned_data['status'],
                user=request.user,
            )

        super().save_model(request, obj, form, change)
