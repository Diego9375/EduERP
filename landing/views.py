from django.contrib.auth import logout
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth.views import LoginView
from landing.registry import ERPRegistry


class HomeView(TemplateView):
    template_name = "landing/home.html"


class CustomLoginView(LoginView):
    template_name = 'landing/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('modules')

class CustomLogoutView(View):

    def post(self, request):
        logout(request)
        return redirect('home')

class ModulesView(TemplateView):
    template_name = "landing/modules.html"
    modules = ERPRegistry.get_registered_apps()


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['user'] = self.request.user
            context['mis_modulos'] = ERPRegistry.get_registered_apps()

        return context