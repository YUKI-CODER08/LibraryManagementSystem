from django.urls import path
from . import views

urlpatterns = [

    path(
        'register/',
        views.register_view,
        name='register'
    ),

    path(
        'login/',
        views.CustomLoginView.as_view(),
        name='login'
    ),

    path(
    'logout/',
    views.logout_view,
    name='logout'
),

    path(
        'dashboard/',
        views.user_dashboard_view,
        name='user_dashboard'
    ),
    path(
    'profile/',
    views.user_profile_view,
    name='user_profile'
),
    path(
    'change-password/',
    views.CustomPasswordChangeView.as_view(),
    name='change_password'
),

]