__all__ = ()


import django.contrib.auth.views
import django.urls

import users.views

app_name = 'users'

activate_path = django.urls.path(
    'activate/<username>',
    users.views.activate,
    name='activate',
)

login_path = django.urls.path(
    'login/',
    django.contrib.auth.views.LoginView.as_view(
        template_name='users/login.html',
    ),
    name='login',
)

logout_path = django.urls.path(
    'logout/',
    django.contrib.auth.views.LogoutView.as_view(
        template_name='users/logout.html',
    ),
    name='logout',
)

password_chage_path = django.urls.path(
    'password_change/',
    django.contrib.auth.views.PasswordChangeView.as_view(
        template_name='users/password_change.html',
    ),
    name='password_change',
)

password_chage_done_path = django.urls.path(
    'password_change/done/',
    django.contrib.auth.views.PasswordChangeDoneView.as_view(
        template_name='users/password_change_done.html',
    ),
    name='password_change_done',
)

password_reset_path = django.urls.path(
    'password_reset/',
    django.contrib.auth.views.PasswordResetView.as_view(
        template_name='users/password_reset.html',
    ),
    name='password_reset',
)

password_reset_done_path = django.urls.path(
    'password_reset/done/',
    django.contrib.auth.views.PasswordResetDoneView.as_view(
        template_name='users/password_reset_done.html',
    ),
    name='password_reset_done',
)

password_reset_confirm_path = django.urls.path(
    'password_reset/confirm/',
    django.contrib.auth.views.PasswordResetConfirmView.as_view(
        template_name='users/password_reset_confirm.html',
    ),
    name='password_reset_confirm',
)

password_reset_complete_path = django.urls.path(
    'password_reset/complete/',
    django.contrib.auth.views.PasswordResetCompleteView.as_view(
        template_name='users/password_reset_complete.html',
    ),
    name='password_reset_complete',
)

profile_path = django.urls.path(
    'profile/',
    users.views.profile,
    name='profile',
)

user_list = django.urls.path(
    'user_list/',
    users.views.user_list,
    name='user_list',
)

user_detail = django.urls.path(
    'user_detail/<pk>/',
    users.views.user_detail,
    name='user_detail',
)

signup_path = django.urls.path(
    'signup/',
    users.views.signup,
    name='signup',
)

urlpatterns = [
    activate_path,
    login_path,
    logout_path,
    password_chage_path,
    password_chage_done_path,
    password_reset_path,
    password_reset_done_path,
    password_reset_confirm_path,
    password_reset_complete_path,
    profile_path,
    user_list,
    user_detail,
    signup_path,
]
