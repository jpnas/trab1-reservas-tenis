from django.contrib import admin
from .models import Quadra, Reserva

@admin.register(Quadra)
class QuadraAdmin(admin.ModelAdmin):
    list_display = ("nome", "horario_funcionamento")
    search_fields = ("nome",)

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ("quadra", "data", "hora_inicio", "hora_fim", "usuario", "status")
    list_filter = ("quadra", "data", "status")
    search_fields = ("usuario__username", "observacao")