"""
Configuración de URLs del proyecto Salud Vital.

Proyecto: Sistema de Salud Vital - EVA2 Backend
Autor: Mabel Blasi - Sección AP-172-N4
Fecha: Octubre 2025
Propósito: Define las rutas principales del proyecto incluyendo:
          - Rutas de la app clínica (CRUD con templates)
          - Rutas de la API REST (bajo /api/)
          - Documentación Swagger/OpenAPI (bajo /docs/)
          - Admin de Django
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Configuración de documentación Swagger/OpenAPI
schema_view = get_schema_view(
    openapi.Info(
        title="API - Sistema de Salud Vital",
        default_version='v1',
        description="""
# Sistema de Gestión de Clínica Médica

**Desarrollado por:** Mabel Blasi - Sección AP-172-N4 - Año 2025

## 📋 Descripción
API REST completa para la gestión de una clínica médica, incluyendo pacientes, médicos, 
consultas, tratamientos, medicamentos y recetas.

## 🔧 Recursos Disponibles

### 1. Especialidades (`/api/especialidades/`)
Gestión de especialidades médicas con filtros de búsqueda.

### 2. Aseguradoras (`/api/aseguradoras/`)
Gestión de aseguradoras de salud (tabla adicional).

### 3. Pacientes (`/api/pacientes/`)
Gestión de pacientes vinculados a aseguradoras.
- Filtros: Por aseguradora, búsqueda por nombre/RUT

### 4. Médicos (`/api/medicos/`)
Gestión de médicos con especialidad.
- **Mejora:** Campo tipo_contrato con CHOICES (Planta, Contrato, Part-Time, Honorarios)
- Filtros: Por especialidad, tipo de contrato
- Acción extra: `GET /api/medicos/por_especialidad/?especialidad_id=X`

### 5. Consultas (`/api/consultas/`)
Gestión de consultas médicas entre pacientes y médicos.
- Filtros: Por paciente, médico, rango de fechas

### 6. Tratamientos (`/api/tratamientos/`)
Gestión de tratamientos asociados a consultas.

### 7. Medicamentos (`/api/medicamentos/`)
Gestión de medicamentos disponibles.
- **Mejora:** Campo via_administracion con CHOICES (Oral, Tópica, IV, IM, SC, Inhalada)
- Acción extra: `GET /api/medicamentos/bajo_stock/`

### 8. Recetas (`/api/recetas/`)
Gestión de recetas médicas con medicamentos.

## ✨ Características
- ✅ CRUD completo (GET, POST, PUT, DELETE)
- ✅ Filtros avanzados con django-filter
- ✅ Paginación (10 items/página)
- ✅ CHOICES en campos específicos
- ✅ Tabla adicional (Aseguradora)
- ✅ 58 objetos de datos de prueba

## 📖 Documentación
- **Swagger UI:** /docs/ (navegable e interactivo)
- **ReDoc:** /redoc/ (alternativo)
- **API Navegable:** /api/ (DRF)

---
**Mabel Blasi | AP-172-N4 | 2025**
        """,
        contact=openapi.Contact(
            name="Mabel Blasi - AP-172-N4",
            email="contacto@saludvital.cl"
        ),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Admin de Django
    path('admin/', admin.site.urls),
    
    # URLs de la aplicación clínica (CRUD con templates)
    path('', include('clinica.urls')),
    
    # API REST endpoints
    path('api/', include('clinica.api_urls')),
    
    # Documentación Swagger/OpenAPI
    path('docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('swagger.json', schema_view.without_ui(cache_timeout=0), name='schema-json'),
]

# Servir archivos estáticos y media en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
