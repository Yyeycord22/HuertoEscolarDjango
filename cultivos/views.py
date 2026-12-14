from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_http_methods
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from .forms import CultivoForm
from .models import Cultivo


@require_http_methods(["GET", "POST"])
def registro(request):
    if request.user.is_authenticated:
        return redirect("cultivos:list")
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Cuenta creada. Ahora puedes iniciar sesión.")
        return redirect("cultivos:login")
    return render(request, "registration/register.html", {"form": form})


class IniciarSesionView(LoginView):
    template_name = "registration/login.html"
    redirect_authenticated_user = True


class CerrarSesionView(LogoutView):
    # Django cierra la sesión mediante una petición POST protegida con CSRF.
    pass


class PanelView(LoginRequiredMixin, TemplateView):
    template_name = "cultivos/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_cultivos"] = Cultivo.objects.filter(usuario=self.request.user).count()
        return context


class CultivoListView(LoginRequiredMixin, ListView):
    model = Cultivo
    template_name = "cultivos/cultivo_list.html"
    context_object_name = "cultivos"

    def get_queryset(self):
        return Cultivo.objects.filter(usuario=self.request.user)


class CultivoCreateView(LoginRequiredMixin, CreateView):
    model = Cultivo
    form_class = CultivoForm
    template_name = "cultivos/cultivo_form.html"
    success_url = reverse_lazy("cultivos:list")

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        messages.success(self.request, "Cultivo guardado correctamente.")
        return super().form_valid(form)


class CultivoUpdateView(LoginRequiredMixin, UpdateView):
    model = Cultivo
    form_class = CultivoForm
    template_name = "cultivos/cultivo_form.html"
    success_url = reverse_lazy("cultivos:list")

    def get_queryset(self):
        return Cultivo.objects.filter(usuario=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, "Cultivo actualizado correctamente.")
        return super().form_valid(form)


class CultivoDeleteView(LoginRequiredMixin, DeleteView):
    model = Cultivo
    template_name = "cultivos/cultivo_confirm_delete.html"
    success_url = reverse_lazy("cultivos:list")

    def get_queryset(self):
        return Cultivo.objects.filter(usuario=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, "Cultivo eliminado correctamente.")
        return super().form_valid(form)
