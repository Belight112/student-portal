# students/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload/', views.upload_assignment, name='upload_assignment'),
    path('success/', views.success_view, name='success'),
    path('results/', views.results_view, name='results'),
]
