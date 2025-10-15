"""
Vistas del Sistema de Salud Vital.

Aplicación: clinica
Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi
Sección: AP-172-N4
Fecha: Octubre 2025
Propósito: Define las vistas basadas en clases (Class-Based Views) para
          el CRUD de todos los modelos usando templates genéricos.
          No se usa el admin de Django para el CRUD.

Vistas implementadas:
- ListView: Para listar registros
- CreateView: Para crear nuevos registros
- UpdateView: Para editar registros existentes
- DeleteView: Para eliminar registros
- TemplateView: Para páginas estáticas (home)
"""

from django.views.generic import (
    ListView, CreateView, UpdateView, DeleteView, TemplateView
)
from django.urls import reverse_lazy
from django.contrib import messages

from .models import (
    Especialidad, Aseguradora, Paciente, Medico,
    ConsultaMedica, Tratamiento, Medicamento, RecetaMedica
)
from .forms import (
    EspecialidadForm, AseguradoraForm, PacienteForm, MedicoForm,
    ConsultaMedicaForm, TratamientoForm, MedicamentoForm, RecetaMedicaForm
)


# ========== Home ==========
class HomeView(TemplateView):
    """Vista de página de inicio."""
    template_name = 'clinica/home.html'


# ========== Especialidad CRUD ==========
class EspecialidadListView(ListView):
    """Lista de especialidades con búsqueda."""
    model = Especialidad
    template_name = 'clinica/list_generic.html'
    context_object_name = 'object_list'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(nombre__icontains=search)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Especialidades Médicas'
        context['fields'] = ['nombre', 'descripcion']
        context['create_url'] = reverse_lazy('clinica:especialidad_create')
        context['update_url_name'] = 'clinica:especialidad_update'
        context['delete_url_name'] = 'clinica:especialidad_delete'
        context['icon'] = 'fa-graduation-cap'
        context['search_value'] = self.request.GET.get('search', '')
        context['search_placeholder'] = 'Buscar por nombre...'
        return context


class EspecialidadCreateView(CreateView):
    """Crear especialidad."""
    model = Especialidad
    form_class = EspecialidadForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:especialidad_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Nueva Especialidad'
        context['cancel_url'] = reverse_lazy('clinica:especialidad_list')
        context['icon'] = 'fa-plus'
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Especialidad creada exitosamente.')
        return super().form_valid(form)


class EspecialidadUpdateView(UpdateView):
    """Actualizar especialidad."""
    model = Especialidad
    form_class = EspecialidadForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:especialidad_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Editar Especialidad'
        context['cancel_url'] = reverse_lazy('clinica:especialidad_list')
        context['is_update'] = True
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Especialidad actualizada exitosamente.')
        return super().form_valid(form)


class EspecialidadDeleteView(DeleteView):
    """Eliminar especialidad."""
    model = Especialidad
    template_name = 'clinica/confirm_delete.html'
    success_url = reverse_lazy('clinica:especialidad_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Especialidad'
        context['cancel_url'] = reverse_lazy('clinica:especialidad_list')
        return context
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Especialidad eliminada exitosamente.')
        return super().delete(request, *args, **kwargs)


# ========== Aseguradora CRUD ==========
class AseguradoraListView(ListView):
    """Lista de aseguradoras con búsqueda."""
    model = Aseguradora
    template_name = 'clinica/list_generic.html'
    context_object_name = 'object_list'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(nombre__icontains=search)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Aseguradoras'
        context['fields'] = ['nombre', 'telefono', 'direccion']
        context['create_url'] = reverse_lazy('clinica:aseguradora_create')
        context['update_url_name'] = 'clinica:aseguradora_update'
        context['delete_url_name'] = 'clinica:aseguradora_delete'
        context['icon'] = 'fa-shield-alt'
        context['search_value'] = self.request.GET.get('search', '')
        context['search_placeholder'] = 'Buscar por nombre...'
        return context


class AseguradoraCreateView(CreateView):
    model = Aseguradora
    form_class = AseguradoraForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:aseguradora_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Nueva Aseguradora'
        context['cancel_url'] = reverse_lazy('clinica:aseguradora_list')
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Aseguradora creada exitosamente.')
        return super().form_valid(form)


class AseguradoraUpdateView(UpdateView):
    model = Aseguradora
    form_class = AseguradoraForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:aseguradora_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Editar Aseguradora'
        context['cancel_url'] = reverse_lazy('clinica:aseguradora_list')
        context['is_update'] = True
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Aseguradora actualizada exitosamente.')
        return super().form_valid(form)


class AseguradoraDeleteView(DeleteView):
    model = Aseguradora
    template_name = 'clinica/confirm_delete.html'
    success_url = reverse_lazy('clinica:aseguradora_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Aseguradora'
        context['cancel_url'] = reverse_lazy('clinica:aseguradora_list')
        return context
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Aseguradora eliminada exitosamente.')
        return super().delete(request, *args, **kwargs)


# ========== Paciente CRUD ==========
class PacienteListView(ListView):
    """Lista de pacientes con búsqueda por nombre y RUT."""
    model = Paciente
    template_name = 'clinica/list_generic.html'
    context_object_name = 'object_list'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset().select_related('aseguradora')
        search = self.request.GET.get('search', '')
        if search:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(nombre__icontains=search) | 
                Q(rut__icontains=search)
            )
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Pacientes'
        context['fields'] = ['nombre', 'rut', 'telefono', 'aseguradora']
        context['create_url'] = reverse_lazy('clinica:paciente_create')
        context['update_url_name'] = 'clinica:paciente_update'
        context['delete_url_name'] = 'clinica:paciente_delete'
        context['icon'] = 'fa-users'
        context['search_value'] = self.request.GET.get('search', '')
        context['search_placeholder'] = 'Buscar por nombre o RUT...'
        return context


class PacienteCreateView(CreateView):
    model = Paciente
    form_class = PacienteForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:paciente_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Nuevo Paciente'
        context['cancel_url'] = reverse_lazy('clinica:paciente_list')
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Paciente creado exitosamente.')
        return super().form_valid(form)


class PacienteUpdateView(UpdateView):
    model = Paciente
    form_class = PacienteForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:paciente_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Editar Paciente'
        context['cancel_url'] = reverse_lazy('clinica:paciente_list')
        context['is_update'] = True
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Paciente actualizado exitosamente.')
        return super().form_valid(form)


class PacienteDeleteView(DeleteView):
    model = Paciente
    template_name = 'clinica/confirm_delete.html'
    success_url = reverse_lazy('clinica:paciente_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Paciente'
        context['cancel_url'] = reverse_lazy('clinica:paciente_list')
        return context
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Paciente eliminado exitosamente.')
        return super().delete(request, *args, **kwargs)


# ========== Medico CRUD ==========
class MedicoListView(ListView):
    """Lista de médicos con búsqueda por nombre y RUT."""
    model = Medico
    template_name = 'clinica/list_generic.html'
    context_object_name = 'object_list'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset().select_related('especialidad')
        search = self.request.GET.get('search', '')
        if search:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(nombre__icontains=search) | 
                Q(rut__icontains=search)
            )
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Médicos'
        context['fields'] = ['nombre', 'rut', 'especialidad', 'tipo_contrato']
        context['create_url'] = reverse_lazy('clinica:medico_create')
        context['update_url_name'] = 'clinica:medico_update'
        context['delete_url_name'] = 'clinica:medico_delete'
        context['icon'] = 'fa-user-md'
        context['search_value'] = self.request.GET.get('search', '')
        context['search_placeholder'] = 'Buscar por nombre o RUT...'
        return context


class MedicoCreateView(CreateView):
    model = Medico
    form_class = MedicoForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:medico_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Nuevo Médico'
        context['cancel_url'] = reverse_lazy('clinica:medico_list')
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Médico creado exitosamente.')
        return super().form_valid(form)


class MedicoUpdateView(UpdateView):
    model = Medico
    form_class = MedicoForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:medico_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Editar Médico'
        context['cancel_url'] = reverse_lazy('clinica:medico_list')
        context['is_update'] = True
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Médico actualizado exitosamente.')
        return super().form_valid(form)


class MedicoDeleteView(DeleteView):
    model = Medico
    template_name = 'clinica/confirm_delete.html'
    success_url = reverse_lazy('clinica:medico_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Médico'
        context['cancel_url'] = reverse_lazy('clinica:medico_list')
        return context
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Médico eliminado exitosamente.')
        return super().delete(request, *args, **kwargs)


# ========== ConsultaMedica CRUD ==========
class ConsultaListView(ListView):
    """Lista de consultas médicas con búsqueda por paciente o médico."""
    model = ConsultaMedica
    template_name = 'clinica/list_generic.html'
    context_object_name = 'object_list'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset().select_related('paciente', 'medico').order_by('-fecha_hora')
        search = self.request.GET.get('search', '')
        if search:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(paciente__nombre__icontains=search) | 
                Q(medico__nombre__icontains=search) |
                Q(motivo__icontains=search)
            )
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Consultas Médicas'
        context['fields'] = ['paciente', 'medico', 'fecha_hora', 'motivo']
        context['create_url'] = reverse_lazy('clinica:consulta_create')
        context['update_url_name'] = 'clinica:consulta_update'
        context['delete_url_name'] = 'clinica:consulta_delete'
        context['icon'] = 'fa-stethoscope'
        context['search_value'] = self.request.GET.get('search', '')
        context['search_placeholder'] = 'Buscar por paciente, médico o motivo...'
        return context


class ConsultaCreateView(CreateView):
    model = ConsultaMedica
    form_class = ConsultaMedicaForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:consulta_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Nueva Consulta Médica'
        context['cancel_url'] = reverse_lazy('clinica:consulta_list')
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Consulta creada exitosamente.')
        return super().form_valid(form)


class ConsultaUpdateView(UpdateView):
    model = ConsultaMedica
    form_class = ConsultaMedicaForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:consulta_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Editar Consulta'
        context['cancel_url'] = reverse_lazy('clinica:consulta_list')
        context['is_update'] = True
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Consulta actualizada exitosamente.')
        return super().form_valid(form)


class ConsultaDeleteView(DeleteView):
    model = ConsultaMedica
    template_name = 'clinica/confirm_delete.html'
    success_url = reverse_lazy('clinica:consulta_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Consulta Médica'
        context['cancel_url'] = reverse_lazy('clinica:consulta_list')
        return context
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Consulta eliminada exitosamente.')
        return super().delete(request, *args, **kwargs)


# ========== Tratamiento CRUD ==========
class TratamientoListView(ListView):
    """Lista de tratamientos con búsqueda."""
    model = Tratamiento
    template_name = 'clinica/list_generic.html'
    context_object_name = 'object_list'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset().select_related('consulta')
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(descripcion__icontains=search)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Tratamientos'
        context['fields'] = ['consulta', 'descripcion', 'duracion_dias']
        context['create_url'] = reverse_lazy('clinica:tratamiento_create')
        context['update_url_name'] = 'clinica:tratamiento_update'
        context['delete_url_name'] = 'clinica:tratamiento_delete'
        context['search_value'] = self.request.GET.get('search', '')
        context['search_placeholder'] = 'Buscar por descripción...'
        return context


class TratamientoCreateView(CreateView):
    model = Tratamiento
    form_class = TratamientoForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:tratamiento_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Nuevo Tratamiento'
        context['cancel_url'] = reverse_lazy('clinica:tratamiento_list')
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Tratamiento creado exitosamente.')
        return super().form_valid(form)


class TratamientoUpdateView(UpdateView):
    model = Tratamiento
    form_class = TratamientoForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:tratamiento_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Editar Tratamiento'
        context['cancel_url'] = reverse_lazy('clinica:tratamiento_list')
        context['is_update'] = True
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Tratamiento actualizado exitosamente.')
        return super().form_valid(form)


class TratamientoDeleteView(DeleteView):
    model = Tratamiento
    template_name = 'clinica/confirm_delete.html'
    success_url = reverse_lazy('clinica:tratamiento_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Tratamiento'
        context['cancel_url'] = reverse_lazy('clinica:tratamiento_list')
        return context
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Tratamiento eliminado exitosamente.')
        return super().delete(request, *args, **kwargs)


# ========== Medicamento CRUD ==========
class MedicamentoListView(ListView):
    """Lista de medicamentos con búsqueda por nombre."""
    model = Medicamento
    template_name = 'clinica/list_generic.html'
    context_object_name = 'object_list'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(nombre__icontains=search)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Medicamentos'
        context['fields'] = ['nombre', 'via_administracion', 'stock']
        context['create_url'] = reverse_lazy('clinica:medicamento_create')
        context['update_url_name'] = 'clinica:medicamento_update'
        context['delete_url_name'] = 'clinica:medicamento_delete'
        context['icon'] = 'fa-pills'
        context['search_value'] = self.request.GET.get('search', '')
        context['search_placeholder'] = 'Buscar por nombre...'
        return context


class MedicamentoCreateView(CreateView):
    model = Medicamento
    form_class = MedicamentoForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:medicamento_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Nuevo Medicamento'
        context['cancel_url'] = reverse_lazy('clinica:medicamento_list')
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Medicamento creado exitosamente.')
        return super().form_valid(form)


class MedicamentoUpdateView(UpdateView):
    model = Medicamento
    form_class = MedicamentoForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:medicamento_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Editar Medicamento'
        context['cancel_url'] = reverse_lazy('clinica:medicamento_list')
        context['is_update'] = True
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Medicamento actualizado exitosamente.')
        return super().form_valid(form)


class MedicamentoDeleteView(DeleteView):
    model = Medicamento
    template_name = 'clinica/confirm_delete.html'
    success_url = reverse_lazy('clinica:medicamento_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Medicamento'
        context['cancel_url'] = reverse_lazy('clinica:medicamento_list')
        return context
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Medicamento eliminado exitosamente.')
        return super().delete(request, *args, **kwargs)


# ========== RecetaMedica CRUD ==========
class RecetaListView(ListView):
    """Lista de recetas médicas con búsqueda por medicamento."""
    model = RecetaMedica
    template_name = 'clinica/list_generic.html'
    context_object_name = 'object_list'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset().select_related('consulta', 'medicamento')
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(medicamento__nombre__icontains=search)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Recetas Médicas'
        context['fields'] = ['consulta', 'medicamento', 'dosis', 'frecuencia', 'duracion']
        context['create_url'] = reverse_lazy('clinica:receta_create')
        context['update_url_name'] = 'clinica:receta_update'
        context['delete_url_name'] = 'clinica:receta_delete'
        context['icon'] = 'fa-prescription'
        context['search_value'] = self.request.GET.get('search', '')
        context['search_placeholder'] = 'Buscar por medicamento...'
        return context


class RecetaCreateView(CreateView):
    model = RecetaMedica
    form_class = RecetaMedicaForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:receta_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Nueva Receta Médica'
        context['cancel_url'] = reverse_lazy('clinica:receta_list')
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Receta creada exitosamente.')
        return super().form_valid(form)


class RecetaUpdateView(UpdateView):
    model = RecetaMedica
    form_class = RecetaMedicaForm
    template_name = 'clinica/form_generic.html'
    success_url = reverse_lazy('clinica:receta_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Editar Receta'
        context['cancel_url'] = reverse_lazy('clinica:receta_list')
        context['is_update'] = True
        return context
    
    def form_valid(self, form):
        messages.success(self.request, 'Receta actualizada exitosamente.')
        return super().form_valid(form)


class RecetaDeleteView(DeleteView):
    model = RecetaMedica
    template_name = 'clinica/confirm_delete.html'
    success_url = reverse_lazy('clinica:receta_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Receta Médica'
        context['cancel_url'] = reverse_lazy('clinica:receta_list')
        return context
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Receta eliminada exitosamente.')
        return super().delete(request, *args, **kwargs)
