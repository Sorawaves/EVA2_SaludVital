"""
URLs de la API REST para la aplicación Clínica.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Define las rutas de la API REST usando Router de DRF.
          Todas las rutas están bajo el prefijo /api/
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import (
    EspecialidadViewSet, AseguradoraViewSet, PacienteViewSet,
    MedicoViewSet, ConsultaMedicaViewSet, TratamientoViewSet,
    MedicamentoViewSet, RecetaMedicaViewSet
)

# Router para registrar los ViewSets
router = DefaultRouter()
router.register(r'especialidades', EspecialidadViewSet, basename='especialidad')
router.register(r'aseguradoras', AseguradoraViewSet, basename='aseguradora')
router.register(r'pacientes', PacienteViewSet, basename='paciente')
router.register(r'medicos', MedicoViewSet, basename='medico')
router.register(r'consultas', ConsultaMedicaViewSet, basename='consulta')
router.register(r'tratamientos', TratamientoViewSet, basename='tratamiento')
router.register(r'medicamentos', MedicamentoViewSet, basename='medicamento')
router.register(r'recetas', RecetaMedicaViewSet, basename='receta')

urlpatterns = [
    path('', include(router.urls)),
]
