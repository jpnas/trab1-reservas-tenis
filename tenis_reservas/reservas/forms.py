from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Reserva, Quadra
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
import re
from typing import List, Optional

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ["quadra", "data", "hora_inicio", "hora_fim", "observacao"]
        widgets = {
            'data': forms.DateInput(attrs={'type': 'date'}),
            'hora_inicio': forms.TimeInput(attrs={'type': 'time'}),
            'hora_fim': forms.TimeInput(attrs={'type': 'time'}),
        }


class HorarioFuncionamentoWidget(forms.MultiWidget):
    def __init__(self):
        widgets_list = [
            forms.TimeInput(attrs={"type": "time", "class": "hora-input"}),
            forms.TimeInput(attrs={"type": "time", "class": "hora-input"}),
        ]
        super().__init__(widgets_list)

    def decompress(self, value: Optional[str]) -> List[Optional[str]]:
        if not value:
            return [None, None]
        matched = re.split(r"\s*às\s*|\s*-\s*", value)
        if len(matched) == 2:
            return [matched[0], matched[1]]
        return [None, None]

    def render(self, name, value, attrs=None, renderer=None):
        if value is None or isinstance(value, str):
            value = self.decompress(value)
        rendered_widgets = [
            w.render(f"{name}_{i}", value[i] if value else None, attrs, renderer)
            for i, w in enumerate(self.widgets)
        ]
        html = (
            '<span class="horario-range">'
            f"{rendered_widgets[0]}"
            '<span class="sep"> às </span>'
            f"{rendered_widgets[1]}"
            "</span>"
        )
        return mark_safe(html)


class HorarioFuncionamentoField(forms.MultiValueField):
    widget = HorarioFuncionamentoWidget

    def __init__(self, *args, **kwargs):
        fields = [
            forms.TimeField(required=False),
            forms.TimeField(required=False),
        ]
        super().__init__(fields=fields, require_all_fields=False, *args, **kwargs)

    def compress(self, data_list):
        if not data_list:
            return ""
        inicio, fim = data_list
        if not inicio and not fim:
            return ""
        if not inicio or not fim:
            raise forms.ValidationError(_("Informe os dois horários."))
        return f"{inicio:%H:%M} às {fim:%H:%M}"


class QuadraForm(forms.ModelForm):
    horario_funcionamento = HorarioFuncionamentoField(
        required=False,
        label=_("Horário de funcionamento"),
    )

    class Meta:
        model = Quadra
        fields = ["nome", "horario_funcionamento", "observacao"]


class QuadraCreateForm(QuadraForm):
    class Meta(QuadraForm.Meta):
        fields = ["nome", "horario_funcionamento"]


class ReservaCreateForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ["quadra", "data", "hora_inicio", "hora_fim"]
        widgets = {
            'data': forms.DateInput(attrs={'type': 'date'}),
            'hora_inicio': forms.TimeInput(attrs={'type': 'time'}),
            'hora_fim': forms.TimeInput(attrs={'type': 'time'}),
        }

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True, label='Nome')
    last_name = forms.CharField(max_length=30, required=True, label='Sobrenome')
    
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
        return user