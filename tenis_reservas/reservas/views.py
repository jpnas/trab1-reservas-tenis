from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import login
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView, FormView
from .models import Quadra, Reserva
from .forms import (
    ReservaForm,
    UserRegistrationForm,
    QuadraForm,
    QuadraCreateForm,
    ReservaCreateForm,
)

class HomeView(TemplateView):
    template_name = "home.html"

class UserRegistrationView(FormView):
    template_name = "registration/register.html"
    form_class = UserRegistrationForm
    success_url = reverse_lazy("home")
    
    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        messages.success(self.request, f"Bem-vindo, {user.first_name}! Sua conta foi criada com sucesso.")
        return super().form_valid(form)

class QuadraListView(LoginRequiredMixin, ListView):
    model = Quadra
    paginate_by = 20
    template_name = "quadra/list.html"

class QuadraCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Quadra
    form_class = QuadraCreateForm
    template_name = "quadra/form.html"
    success_url = reverse_lazy("quadra_list")
    def test_func(self):
        return self.request.user.is_staff

class QuadraUpdateView(QuadraCreateView, UpdateView):
    form_class = QuadraCreateForm

class QuadraDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Quadra
    template_name = "quadra/confirm_delete.html"
    success_url = reverse_lazy("quadra_list")
    def test_func(self):
        return self.request.user.is_staff

class ReservaListView(LoginRequiredMixin, ListView):
    model = Reserva
    paginate_by = 20
    template_name = "reserva/list.html"
    def get_queryset(self):
        qs = super().get_queryset()
        return qs if self.request.user.is_staff else qs.filter(usuario=self.request.user)

class ReservaDetailView(LoginRequiredMixin, DetailView):
    model = Reserva
    template_name = "reserva/detail.html"
    def get_queryset(self):
        qs = super().get_queryset()
        return qs if self.request.user.is_staff else qs.filter(usuario=self.request.user)

class ReservaCreateView(LoginRequiredMixin, CreateView):
    model = Reserva
    form_class = ReservaCreateForm
    template_name = "reserva/form.html"
    success_url = reverse_lazy("reserva_list")
    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)

class IsOwnerOrStaffMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        return self.request.user.is_staff or obj.usuario == self.request.user

class ReservaUpdateView(LoginRequiredMixin, IsOwnerOrStaffMixin, UpdateView):
    model = Reserva
    form_class = ReservaCreateForm
    template_name = "reserva/form.html"
    success_url = reverse_lazy("reserva_list")

class ReservaDeleteView(LoginRequiredMixin, IsOwnerOrStaffMixin, DeleteView):
    model = Reserva
    template_name = "reserva/confirm_delete.html"
    success_url = reverse_lazy("reserva_list")