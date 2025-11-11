# main/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # 🏠 Home
    path('', views.home, name='home'),

    # 📊 Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # 🗣️ Process voice command (AJAX POST)
    path('process_voice/', views.process_voice, name='process_voice'),

    # 👤 Register
    path('register/', views.register_view, name='register'),

    # 🔐 Login (using Django built-in view)
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    # 🚪 Logout
    path('logout/', views.logout_view, name='logout'),
]
