"""
Formularios Django para el Sistema de Salud Vital.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Define formularios ModelForm para la creación y edición
          de registros en las vistas HTML (CRUD con templates).
          Incluye validaciones y widgets personalizados.
"""

from django import forms
from .models import (
    Especialidad, Aseguradora, Paciente, Medico,
    ConsultaMedica, Tratamiento, Medicamento, RecetaMedica
)


class EspecialidadForm(forms.ModelForm):
    """Formulario para Especialidad."""
    
    class Meta:
        model = Especialidad
        fields = ['nombre', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class AseguradoraForm(forms.ModelForm):
    """Formulario para Aseguradora."""
    
    class Meta:
        model = Aseguradora
        fields = ['nombre', 'telefono', 'direccion']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control'}),
        }


class PacienteForm(forms.ModelForm):
    """Formulario para Paciente con validación de RUT."""
    
    class Meta:
        model = Paciente
        fields = ['nombre', 'rut', 'fecha_nacimiento', 'telefono', 'direccion', 'aseguradora']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'rut': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '12345678-9'}),
            'fecha_nacimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control'}),
            'aseguradora': forms.Select(attrs={'class': 'form-select'}),
        }
    
    def clean_rut(self):
        """Validación básica del RUT."""
        rut = self.cleaned_data.get('rut')
        if rut and len(rut) < 8:
            raise forms.ValidationError("El RUT debe tener al menos 8 caracteres")
        return rut


class MedicoForm(forms.ModelForm):
    """Formulario para Medico."""
    
    class Meta:
        model = Medico
        fields = ['nombre', 'rut', 'telefono', 'especialidad', 'tipo_contrato']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'rut': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '12345678-9'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'especialidad': forms.Select(attrs={'class': 'form-select'}),
            'tipo_contrato': forms.Select(attrs={'class': 'form-select'}),
        }


class ConsultaMedicaForm(forms.ModelForm):
    """Formulario para ConsultaMedica."""
    
    class Meta:
        model = ConsultaMedica
        fields = ['paciente', 'medico', 'fecha_hora', 'motivo', 'diagnostico']
        widgets = {
            'paciente': forms.Select(attrs={'class': 'form-select'}),
            'medico': forms.Select(attrs={'class': 'form-select'}),
            'fecha_hora': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'motivo': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'diagnostico': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class TratamientoForm(forms.ModelForm):
    """Formulario para Tratamiento."""
    
    class Meta:
        model = Tratamiento
        fields = ['consulta', 'descripcion', 'duracion_dias']
        widgets = {
            'consulta': forms.Select(attrs={'class': 'form-select'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'duracion_dias': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }


class MedicamentoForm(forms.ModelForm):
    """Formulario para Medicamento."""
    
    class Meta:
        model = Medicamento
        fields = ['nombre', 'via_administracion', 'stock']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'via_administracion': forms.Select(attrs={'class': 'form-select'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
        }


class RecetaMedicaForm(forms.ModelForm):
    """Formulario para RecetaMedica."""
    
    class Meta:
        model = RecetaMedica
        fields = ['consulta', 'medicamento', 'dosis', 'frecuencia', 'duracion']
        widgets = {
            'consulta': forms.Select(attrs={'class': 'form-select'}),
            'medicamento': forms.Select(attrs={'class': 'form-select'}),
            'dosis': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 500mg'}),
            'frecuencia': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Cada 8 horas'}),
            'duracion': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }
