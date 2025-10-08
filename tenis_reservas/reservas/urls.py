from django.urls import path
from .views import (
    HomeView, UserRegistrationView,
    QuadraListView, QuadraCreateView, QuadraUpdateView, QuadraDeleteView,
    ReservaListView, ReservaDetailView, ReservaCreateView, ReservaUpdateView, ReservaDeleteView,
)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("registro/", UserRegistrationView.as_view(), name="register"),

    path("quadras/", QuadraListView.as_view(), name="quadra_list"),
    path("quadras/novo/", QuadraCreateView.as_view(), name="quadra_create"),
    path("quadras/<int:pk>/editar/", QuadraUpdateView.as_view(), name="quadra_update"),
    path("quadras/<int:pk>/excluir/", QuadraDeleteView.as_view(), name="quadra_delete"),

    path("reservas/", ReservaListView.as_view(), name="reserva_list"),
    path("reservas/nova/", ReservaCreateView.as_view(), name="reserva_create"),
    path("reservas/<int:pk>/", ReservaDetailView.as_view(), name="reserva_detail"),
    path("reservas/<int:pk>/editar/", ReservaUpdateView.as_view(), name="reserva_update"),
    path("reservas/<int:pk>/excluir/", ReservaDeleteView.as_view(), name="reserva_delete"),
]