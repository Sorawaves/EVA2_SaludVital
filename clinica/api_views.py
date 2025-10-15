"""
Vistas API REST para el Sistema de Salud Vital.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Define los ViewSets de Django REST Framework para exponer
          endpoints CRUD de todos los modelos. Incluye filtros,
          búsqueda y ordenamiento.

Endpoints disponibles:
- /api/especialidades/
- /api/aseguradoras/
- /api/pacientes/
- /api/medicos/
- /api/consultas/
- /api/tratamientos/
- /api/medicamentos/
- /api/recetas/
"""

from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import (
    Especialidad, Aseguradora, Paciente, Medico,
    ConsultaMedica, Tratamiento, Medicamento, RecetaMedica
)
from .serializers import (
    EspecialidadSerializer, AseguradoraSerializer, PacienteSerializer,
    MedicoSerializer, ConsultaMedicaSerializer, ConsultaMedicaListSerializer,
    TratamientoSerializer, MedicamentoSerializer, RecetaMedicaSerializer
)
from .filters import (
    MedicoFilter, ConsultaMedicaFilter, RecetaMedicaFilter,
    PacienteFilter, TratamientoFilter, MedicamentoFilter
)


class EspecialidadViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar Especialidades.
    
    Permite:
    - list: Listar todas las especialidades
    - create: Crear nueva especialidad
    - retrieve: Ver detalle de una especialidad
    - update: Actualizar especialidad
    - partial_update: Actualización parcial
    - destroy: Eliminar especialidad
    """
    queryset = Especialidad.objects.all()
    serializer_class = EspecialidadSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'descripcion']
    ordering_fields = ['nombre']
    ordering = ['nombre']


class AseguradoraViewSet(viewsets.ModelViewSet):
    """ViewSet para gestionar Aseguradoras."""
    queryset = Aseguradora.objects.all()
    serializer_class = AseguradoraSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'telefono']
    ordering_fields = ['nombre']
    ordering = ['nombre']


class PacienteViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar Pacientes.
    Incluye filtros por nombre, RUT y aseguradora.
    """
    queryset = Paciente.objects.select_related('aseguradora').all()
    serializer_class = PacienteSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = PacienteFilter
    search_fields = ['nombre', 'rut']
    ordering_fields = ['nombre', 'fecha_nacimiento']
    ordering = ['nombre']


class MedicoViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar Médicos.
    Incluye filtros por especialidad y tipo de contrato.
    """
    queryset = Medico.objects.select_related('especialidad').all()
    serializer_class = MedicoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = MedicoFilter
    search_fields = ['nombre', 'rut']
    ordering_fields = ['nombre', 'especialidad__nombre']
    ordering = ['nombre']
    
    @action(detail=False, methods=['get'])
    def por_especialidad(self, request):
        """Endpoint personalizado: agrupa médicos por especialidad."""
        especialidad_id = request.query_params.get('especialidad')
        if especialidad_id:
            medicos = self.queryset.filter(especialidad_id=especialidad_id)
            serializer = self.get_serializer(medicos, many=True)
            return Response(serializer.data)
        return Response({'error': 'Debe proporcionar el parámetro especialidad'}, status=400)


class ConsultaMedicaViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar Consultas Médicas.
    Incluye filtros por paciente, médico y rango de fechas.
    """
    queryset = ConsultaMedica.objects.select_related(
        'paciente', 'medico'
    ).prefetch_related('tratamientos', 'recetas').all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ConsultaMedicaFilter
    search_fields = ['paciente__nombre', 'medico__nombre', 'motivo']
    ordering_fields = ['fecha_hora']
    ordering = ['-fecha_hora']
    
    def get_serializer_class(self):
        """Usar serializer simplificado para listado."""
        if self.action == 'list':
            return ConsultaMedicaListSerializer
        return ConsultaMedicaSerializer


class TratamientoViewSet(viewsets.ModelViewSet):
    """ViewSet para gestionar Tratamientos."""
    queryset = Tratamiento.objects.select_related('consulta').all()
    serializer_class = TratamientoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = TratamientoFilter
    search_fields = ['descripcion']


class MedicamentoViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar Medicamentos.
    Incluye filtros por nombre, vía de administración y stock.
    """
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = MedicamentoFilter
    search_fields = ['nombre']
    ordering_fields = ['nombre', 'stock']
    ordering = ['nombre']
    
    @action(detail=False, methods=['get'])
    def bajo_stock(self, request):
        """Endpoint personalizado: medicamentos con stock bajo (< 10)."""
        medicamentos = self.queryset.filter(stock__lt=10)
        serializer = self.get_serializer(medicamentos, many=True)
        return Response(serializer.data)


class RecetaMedicaViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar Recetas Médicas.
    Incluye filtros por medicamento y paciente.
    """
    queryset = RecetaMedica.objects.select_related('consulta', 'medicamento').all()
    serializer_class = RecetaMedicaSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = RecetaMedicaFilter
    search_fields = ['medicamento__nombre', 'dosis']
