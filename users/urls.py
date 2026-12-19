from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from users import views

app_name = 'users'

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='catalog:home'), name='logout'),
    path('profile/', views.ProfileUpdateView.as_view(), name='profile'),
]
