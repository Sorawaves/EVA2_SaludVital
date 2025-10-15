"""
Serializers para la API REST del Sistema de Salud Vital.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi
Sección: AP-172-N4
Fecha: Octubre 2025
Propósito: Define los serializers de Django REST Framework para convertir
          los modelos en JSON y viceversa. Incluye validaciones y
          representaciones anidadas para facilitar el consumo de la API.
"""

from rest_framework import serializers
from .models import (
    Especialidad, Aseguradora, Paciente, Medico,
    ConsultaMedica, Tratamiento, Medicamento, RecetaMedica
)


class EspecialidadSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Especialidad."""
    
    class Meta:
        model = Especialidad
        fields = ['id', 'nombre', 'descripcion']


class AseguradoraSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Aseguradora."""
    
    class Meta:
        model = Aseguradora
        fields = ['id', 'nombre', 'telefono', 'direccion']


class PacienteSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Paciente con información de aseguradora."""
    
    aseguradora_nombre = serializers.CharField(source='aseguradora.nombre', read_only=True)
    
    class Meta:
        model = Paciente
        fields = [
            'id', 'nombre', 'rut', 'fecha_nacimiento', 
            'telefono', 'direccion', 'aseguradora', 'aseguradora_nombre'
        ]
    
    def validate_rut(self, value):
        """Validación básica del formato RUT."""
        if not value or len(value) < 8:
            raise serializers.ValidationError("RUT debe tener al menos 8 caracteres")
        return value


class MedicoSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Medico con información de especialidad."""
    
    especialidad_nombre = serializers.CharField(source='especialidad.nombre', read_only=True)
    tipo_contrato_display = serializers.CharField(source='get_tipo_contrato_display', read_only=True)
    
    class Meta:
        model = Medico
        fields = [
            'id', 'nombre', 'rut', 'telefono', 
            'especialidad', 'especialidad_nombre',
            'tipo_contrato', 'tipo_contrato_display'
        ]


class TratamientoSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Tratamiento."""
    
    class Meta:
        model = Tratamiento
        fields = ['id', 'consulta', 'descripcion', 'duracion_dias']


class MedicamentoSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Medicamento."""
    
    via_administracion_display = serializers.CharField(
        source='get_via_administracion_display', 
        read_only=True
    )
    
    class Meta:
        model = Medicamento
        fields = [
            'id', 'nombre', 'via_administracion', 
            'via_administracion_display', 'stock'
        ]


class RecetaMedicaSerializer(serializers.ModelSerializer):
    """Serializer para el modelo RecetaMedica con información de medicamento."""
    
    medicamento_nombre = serializers.CharField(source='medicamento.nombre', read_only=True)
    
    class Meta:
        model = RecetaMedica
        fields = [
            'id', 'consulta', 'medicamento', 'medicamento_nombre',
            'dosis', 'frecuencia', 'duracion'
        ]


class ConsultaMedicaSerializer(serializers.ModelSerializer):
    """
    Serializer para el modelo ConsultaMedica con información anidada.
    Incluye tratamientos y recetas relacionadas.
    """
    
    paciente_nombre = serializers.CharField(source='paciente.nombre', read_only=True)
    medico_nombre = serializers.CharField(source='medico.nombre', read_only=True)
    tratamientos = TratamientoSerializer(many=True, read_only=True)
    recetas = RecetaMedicaSerializer(many=True, read_only=True)
    
    class Meta:
        model = ConsultaMedica
        fields = [
            'id', 'paciente', 'paciente_nombre', 
            'medico', 'medico_nombre',
            'fecha_hora', 'motivo', 'diagnostico',
            'tratamientos', 'recetas'
        ]


class ConsultaMedicaListSerializer(serializers.ModelSerializer):
    """Serializer simplificado para listar consultas (sin datos anidados)."""
    
    paciente_nombre = serializers.CharField(source='paciente.nombre', read_only=True)
    medico_nombre = serializers.CharField(source='medico.nombre', read_only=True)
    
    class Meta:
        model = ConsultaMedica
        fields = [
            'id', 'paciente', 'paciente_nombre', 
            'medico', 'medico_nombre',
            'fecha_hora', 'motivo'
        ]
