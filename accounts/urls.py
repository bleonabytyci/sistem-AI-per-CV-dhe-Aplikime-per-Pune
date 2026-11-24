
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [
    path(
        'login/candidate/',
        views.role_login,
        {'role': 'candidate'},
        name='candidate_login'
    ),
    path(
        'login/company/',
        views.role_login,
        {'role': 'company'},
        name='company_login'
    ),
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='home'),
        name='logout'
    ),
    path(
        'register/candidate/',
        views.candidate_register,
        name='candidate_register'
    ),
    path(
        'register/company/',
        views.company_register,
        name='company_register'
    ),
    path(
        'upload-cv/',
        views.upload_cv,
        name='upload_cv'
    ),
    path(
        'candidate/dashboard/',
        views.candidate_dashboard,
        name='candidate_dashboard'
    ),
    path(
        'company/dashboard/',
        views.company_dashboard,
        name='company_dashboard'
    ),
    path(
        'company/create-job/',
        views.company_create_job,
        name='company_create_job'
    ),
]
