"""
Configuración del Admin de Django.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Registra los modelos en el admin de Django para gestión rápida.
          Nota: El CRUD principal se hace con templates, no con admin.
"""

from django.contrib import admin
from .models import (
    Especialidad, Aseguradora, Paciente, Medico,
    ConsultaMedica, Tratamiento, Medicamento, RecetaMedica
)


@admin.register(Especialidad)
class EspecialidadAdmin(admin.ModelAdmin):
    """Admin para Especialidad."""
    list_display = ['nombre', 'descripcion']
    search_fields = ['nombre']


@admin.register(Aseguradora)
class AseguradoraAdmin(admin.ModelAdmin):
    """Admin para Aseguradora."""
    list_display = ['nombre', 'telefono', 'direccion']
    search_fields = ['nombre']


@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    """Admin para Paciente."""
    list_display = ['nombre', 'rut', 'fecha_nacimiento', 'telefono', 'aseguradora']
    search_fields = ['nombre', 'rut']
    list_filter = ['aseguradora']


@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    """Admin para Medico."""
    list_display = ['nombre', 'rut', 'especialidad', 'tipo_contrato']
    search_fields = ['nombre', 'rut']
    list_filter = ['especialidad', 'tipo_contrato']


@admin.register(ConsultaMedica)
class ConsultaMedicaAdmin(admin.ModelAdmin):
    """Admin para ConsultaMedica."""
    list_display = ['paciente', 'medico', 'fecha_hora', 'motivo']
    search_fields = ['paciente__nombre', 'medico__nombre']
    list_filter = ['fecha_hora', 'medico__especialidad']
    date_hierarchy = 'fecha_hora'


@admin.register(Tratamiento)
class TratamientoAdmin(admin.ModelAdmin):
    """Admin para Tratamiento."""
    list_display = ['consulta', 'descripcion', 'duracion_dias']
    search_fields = ['descripcion']


@admin.register(Medicamento)
class MedicamentoAdmin(admin.ModelAdmin):
    """Admin para Medicamento."""
    list_display = ['nombre', 'via_administracion', 'stock']
    search_fields = ['nombre']
    list_filter = ['via_administracion']


@admin.register(RecetaMedica)
class RecetaMedicaAdmin(admin.ModelAdmin):
    """Admin para RecetaMedica."""
    list_display = ['consulta', 'medicamento', 'dosis', 'frecuencia', 'duracion']
    search_fields = ['medicamento__nombre']
    list_filter = ['medicamento']
