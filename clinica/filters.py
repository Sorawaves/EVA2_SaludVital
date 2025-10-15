"""
Filtros para la API REST del Sistema de Salud Vital.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Define filtros personalizados usando django-filter para permitir
          búsquedas y filtrados avanzados en los endpoints de la API.
          
Filtros implementados:
- Médicos por especialidad
- Consultas por paciente, médico y rango de fechas
- Recetas por medicamento
- Pacientes por aseguradora
"""

import django_filters
from .models import (
    Medico, ConsultaMedica, RecetaMedica, Paciente, Tratamiento, Medicamento
)


class MedicoFilter(django_filters.FilterSet):
    """Filtro para Médicos por especialidad y tipo de contrato."""
    
    nombre = django_filters.CharFilter(lookup_expr='icontains')
    rut = django_filters.CharFilter(lookup_expr='icontains')
    especialidad_nombre = django_filters.CharFilter(
        field_name='especialidad__nombre',
        lookup_expr='icontains'
    )
    
    class Meta:
        model = Medico
        fields = ['especialidad', 'tipo_contrato', 'nombre', 'rut']


class ConsultaMedicaFilter(django_filters.FilterSet):
    """
    Filtro para Consultas Médicas por paciente, médico y fechas.
    Permite búsqueda por rango de fechas.
    """
    
    paciente_nombre = django_filters.CharFilter(
        field_name='paciente__nombre',
        lookup_expr='icontains'
    )
    paciente_rut = django_filters.CharFilter(
        field_name='paciente__rut',
        lookup_expr='icontains'
    )
    medico_nombre = django_filters.CharFilter(
        field_name='medico__nombre',
        lookup_expr='icontains'
    )
    fecha_desde = django_filters.DateTimeFilter(
        field_name='fecha_hora',
        lookup_expr='gte'
    )
    fecha_hasta = django_filters.DateTimeFilter(
        field_name='fecha_hora',
        lookup_expr='lte'
    )
    
    class Meta:
        model = ConsultaMedica
        fields = ['paciente', 'medico', 'fecha_desde', 'fecha_hasta']


class RecetaMedicaFilter(django_filters.FilterSet):
    """Filtro para Recetas Médicas por medicamento y paciente."""
    
    medicamento_nombre = django_filters.CharFilter(
        field_name='medicamento__nombre',
        lookup_expr='icontains'
    )
    paciente_nombre = django_filters.CharFilter(
        field_name='consulta__paciente__nombre',
        lookup_expr='icontains'
    )
    
    class Meta:
        model = RecetaMedica
        fields = ['medicamento', 'consulta']


class PacienteFilter(django_filters.FilterSet):
    """Filtro para Pacientes por nombre, RUT y aseguradora."""
    
    nombre = django_filters.CharFilter(lookup_expr='icontains')
    rut = django_filters.CharFilter(lookup_expr='icontains')
    aseguradora_nombre = django_filters.CharFilter(
        field_name='aseguradora__nombre',
        lookup_expr='icontains'
    )
    
    class Meta:
        model = Paciente
        fields = ['nombre', 'rut', 'aseguradora']


class TratamientoFilter(django_filters.FilterSet):
    """Filtro para Tratamientos por paciente."""
    
    paciente_nombre = django_filters.CharFilter(
        field_name='consulta__paciente__nombre',
        lookup_expr='icontains'
    )
    
    class Meta:
        model = Tratamiento
        fields = ['consulta']


class MedicamentoFilter(django_filters.FilterSet):
    """Filtro para Medicamentos por nombre y vía de administración."""
    
    nombre = django_filters.CharFilter(lookup_expr='icontains')
    stock_minimo = django_filters.NumberFilter(
        field_name='stock',
        lookup_expr='gte'
    )
    
    class Meta:
        model = Medicamento
        fields = ['nombre', 'via_administracion', 'stock_minimo']
