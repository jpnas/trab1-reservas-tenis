from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError

class Quadra(models.Model):
    nome = models.CharField(max_length=80, unique=True)
    horario_funcionamento = models.CharField(max_length=100, blank=True, help_text="Ex: 06:00 às 22:00")
    observacao = models.TextField(blank=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome

STATUS_CHOICES = [
    ("ATIVA", "Ativa"),
    ("CANCELADA", "Cancelada"),
]

class Reserva(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reservas")
    quadra = models.ForeignKey(Quadra, on_delete=models.CASCADE, related_name="reservas")
    data = models.DateField()
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="ATIVA")
    observacao = models.CharField(max_length=140, blank=True)

    class Meta:
        ordering = ["-data", "hora_inicio"]

    def clean(self):
        if self.hora_fim <= self.hora_inicio:
            raise ValidationError("Hora fim deve ser maior que hora início.")
        conflitos = Reserva.objects.filter(
            quadra=self.quadra, data=self.data, status="ATIVA"
        ).exclude(pk=self.pk)
        for r in conflitos:
            if r.hora_inicio < self.hora_fim and self.hora_inicio < r.hora_fim:
                raise ValidationError("Já existe reserva ativa para essa quadra nesse intervalo.")

    def __str__(self):
        return f"{self.quadra} - {self.data} {self.hora_inicio:%H:%M}-{self.hora_fim:%H:%M}"