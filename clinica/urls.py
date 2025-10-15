"""
URLs de la aplicación Clínica (Vistas HTML).

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Define las rutas para las vistas HTML (CRUD con templates).
          Incluye rutas para todos los modelos con nombres coherentes.
"""

from django.urls import path
from . import views

app_name = 'clinica'

urlpatterns = [
    # Home
    path('', views.HomeView.as_view(), name='home'),
    
    # Especialidad URLs
    path('especialidades/', views.EspecialidadListView.as_view(), name='especialidad_list'),
    path('especialidades/crear/', views.EspecialidadCreateView.as_view(), name='especialidad_create'),
    path('especialidades/<int:pk>/editar/', views.EspecialidadUpdateView.as_view(), name='especialidad_update'),
    path('especialidades/<int:pk>/eliminar/', views.EspecialidadDeleteView.as_view(), name='especialidad_delete'),
    
    # Aseguradora URLs
    path('aseguradoras/', views.AseguradoraListView.as_view(), name='aseguradora_list'),
    path('aseguradoras/crear/', views.AseguradoraCreateView.as_view(), name='aseguradora_create'),
    path('aseguradoras/<int:pk>/editar/', views.AseguradoraUpdateView.as_view(), name='aseguradora_update'),
    path('aseguradoras/<int:pk>/eliminar/', views.AseguradoraDeleteView.as_view(), name='aseguradora_delete'),
    
    # Paciente URLs
    path('pacientes/', views.PacienteListView.as_view(), name='paciente_list'),
    path('pacientes/crear/', views.PacienteCreateView.as_view(), name='paciente_create'),
    path('pacientes/<int:pk>/editar/', views.PacienteUpdateView.as_view(), name='paciente_update'),
    path('pacientes/<int:pk>/eliminar/', views.PacienteDeleteView.as_view(), name='paciente_delete'),
    
    # Medico URLs
    path('medicos/', views.MedicoListView.as_view(), name='medico_list'),
    path('medicos/crear/', views.MedicoCreateView.as_view(), name='medico_create'),
    path('medicos/<int:pk>/editar/', views.MedicoUpdateView.as_view(), name='medico_update'),
    path('medicos/<int:pk>/eliminar/', views.MedicoDeleteView.as_view(), name='medico_delete'),
    
    # ConsultaMedica URLs
    path('consultas/', views.ConsultaListView.as_view(), name='consulta_list'),
    path('consultas/crear/', views.ConsultaCreateView.as_view(), name='consulta_create'),
    path('consultas/<int:pk>/editar/', views.ConsultaUpdateView.as_view(), name='consulta_update'),
    path('consultas/<int:pk>/eliminar/', views.ConsultaDeleteView.as_view(), name='consulta_delete'),
    
    # Tratamiento URLs
    path('tratamientos/', views.TratamientoListView.as_view(), name='tratamiento_list'),
    path('tratamientos/crear/', views.TratamientoCreateView.as_view(), name='tratamiento_create'),
    path('tratamientos/<int:pk>/editar/', views.TratamientoUpdateView.as_view(), name='tratamiento_update'),
    path('tratamientos/<int:pk>/eliminar/', views.TratamientoDeleteView.as_view(), name='tratamiento_delete'),
    
    # Medicamento URLs
    path('medicamentos/', views.MedicamentoListView.as_view(), name='medicamento_list'),
    path('medicamentos/crear/', views.MedicamentoCreateView.as_view(), name='medicamento_create'),
    path('medicamentos/<int:pk>/editar/', views.MedicamentoUpdateView.as_view(), name='medicamento_update'),
    path('medicamentos/<int:pk>/eliminar/', views.MedicamentoDeleteView.as_view(), name='medicamento_delete'),
    
    # RecetaMedica URLs
    path('recetas/', views.RecetaListView.as_view(), name='receta_list'),
    path('recetas/crear/', views.RecetaCreateView.as_view(), name='receta_create'),
    path('recetas/<int:pk>/editar/', views.RecetaUpdateView.as_view(), name='receta_update'),
    path('recetas/<int:pk>/eliminar/', views.RecetaDeleteView.as_view(), name='receta_delete'),
]
