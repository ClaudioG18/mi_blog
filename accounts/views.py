from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from .models import Perfil

class MyLogin(LoginView):
    template_name = 'accounts/login.html'

class MyLogout(LogoutView):
    template_name = 'accounts/logout.html'

class Register(CreateView):
    form_class = UserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('login')

class ProfileUpdate(LoginRequiredMixin, UpdateView):
    model = Perfil
    template_name = 'accounts/profile_edit.html'
    fields = ['bio', 'avatar', 'link']
    success_url = reverse_lazy('post_list')

    def get_object(self):
        perfil, created = Perfil.objects.get_or_create(user=self.request.user)
        return perfil