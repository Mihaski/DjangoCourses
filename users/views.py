from django.contrib.auth import login
from django.core.mail import send_mail
from django.shortcuts import render

# Create your views here.

from django.urls import reverse_lazy
from django.views.generic.edit import CreateView

from config import settings
from .forms import CustomUserCreationForm


class RegisterView(CreateView):
    template_name = 'users/register.html'
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('catalog:home')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        self.send_welcome_email(user.email)
        return super().form_valid(form)

    def send_welcome_email(self, user_email):
        subject = 'Добро пожаловать нф сайт'
        message = 'Спасибо, что зарегистрировались на нашем сайте!'
        recipient_list = [user_email]
        from_email = settings.EMAIL_HOST_USER
        send_mail(subject, message, from_email, recipient_list)