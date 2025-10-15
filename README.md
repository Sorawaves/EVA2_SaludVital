# Sistema de Salud Vital - EVA2 Backend

**Proyecto:** Sistema de Gestión de Clínica Médica  
**Desarrollado por:** Mabel Blasi  
**Sección:** AP-172-N4  
**Año:** 2025  
**Tecnologías:** Django 4.2.7 + Django REST Framework 3.14.0 + PostgreSQL

---

## � Instalación desde GitHub

### Requisitos Previos
- Python 3.10 o superior
- PostgreSQL 12 o superior
- Git

### Pasos de Instalación

#### 1. Clonar el repositorio
```bash
git clone https://github.com/Sorawaves/EVA2_SaludVital.git
cd EVA2_SaludVital
```

#### 2. Crear y activar entorno virtual
```bash
# Windows
python -m venv eva2
.\eva2\Scripts\activate

# Linux/Mac
python3 -m venv eva2
source eva2/bin/activate
```

#### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

#### 4. Configurar variables de entorno
Crear archivo `.env` en la raíz del proyecto (copiar desde `.env.example`):
```env
SECRET_KEY=tu-clave-secreta-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=salud_vital_db
DB_USER=postgres
DB_PASSWORD=TU_PASSWORD_POSTGRESQL
DB_HOST=localhost
DB_PORT=5432
```

#### 5. Crear base de datos en PostgreSQL
```sql
CREATE DATABASE salud_vital_db;
```

#### 6. Ejecutar migraciones
```bash
python manage.py migrate
```

#### 7. Cargar datos de prueba (opcional)
```bash
python manage.py loaddata clinica/fixtures/initial_data.json
```

#### 8. Crear superusuario
```bash
python manage.py createsuperuser
```

#### 9. Iniciar servidor
```bash
python manage.py runserver
```

#### 10. Acceder al sistema
- **Web:** http://127.0.0.1:8000/
- **API:** http://127.0.0.1:8000/api/
- **Documentación:** http://127.0.0.1:8000/docs/

---

## 📚 Documentación de la API

### Swagger UI (Interactivo)
```
http://127.0.0.1:8000/docs/
```
**Características:**
- ✅ Navegable e interactivo
- ✅ Probar endpoints directamente desde el navegador
- ✅ Ver esquemas de request/response
- ✅ Filtros documentados

### ReDoc (Alternativo)
```
http://127.0.0.1:8000/redoc/
```

### API Navegable (DRF)
```
http://127.0.0.1:8000/api/
```

---

## 🔧 Endpoints Principales

| Recurso | Endpoint | Métodos |
|---------|----------|---------|
| Especialidades | `/api/especialidades/` | GET, POST, PUT, DELETE |
| Aseguradoras | `/api/aseguradoras/` | GET, POST, PUT, DELETE |
| Pacientes | `/api/pacientes/` | GET, POST, PUT, DELETE |
| Médicos | `/api/medicos/` | GET, POST, PUT, DELETE |
| Consultas | `/api/consultas/` | GET, POST, PUT, DELETE |
| Tratamientos | `/api/tratamientos/` | GET, POST, PUT, DELETE |
| Medicamentos | `/api/medicamentos/` | GET, POST, PUT, DELETE |
| Recetas | `/api/recetas/` | GET, POST, PUT, DELETE |

---

## 💻 Interfaz Web (CRUD sin Admin)

Todas las páginas incluyen **búsqueda en tiempo real** por campos clave.

| Módulo | URL | Búsqueda por |
|--------|-----|--------------|
| Especialidades | http://127.0.0.1:8000/especialidades/ | Nombre |
| Aseguradoras | http://127.0.0.1:8000/aseguradoras/ | Nombre |
| Pacientes | http://127.0.0.1:8000/pacientes/ | Nombre, RUT |
| Médicos | http://127.0.0.1:8000/medicos/ | Nombre, RUT |
| Consultas | http://127.0.0.1:8000/consultas/ | Paciente, Médico, Motivo |
| Tratamientos | http://127.0.0.1:8000/tratamientos/ | Descripción |
| Medicamentos | http://127.0.0.1:8000/medicamentos/ | Nombre |
| Recetas | http://127.0.0.1:8000/recetas/ | Medicamento |

**Características:**
- ✅ Búsqueda instantánea con barra de filtrado
- ✅ Paginación (10 registros por página)
- ✅ Contador de resultados
- ✅ Templates genéricos reutilizables

---

## 🔐 Credenciales

### Admin Django
```
Usuario: admin
Contraseña: admin123
URL: http://127.0.0.1:8000/admin/
```

### PostgreSQL
```
Base de datos: salud_vital_db
Usuario: postgres
Contraseña: 2025
Host: localhost
Puerto: 5432
```

---

## ✅ Requerimientos Cumplidos

### 1. Entorno Virtual
- ✅ Nombre: `eva2`
- ✅ Python 3.12
- ✅ Dependencias en `requirements.txt`

### 2. Base de Datos
- ✅ PostgreSQL configurado
- ✅ Variables de entorno en `.env`
- ✅ Migraciones aplicadas

### 3. Modelos (8 tablas)
- ✅ Especialidad
- ✅ Aseguradora (mejora: tabla adicional)
- ✅ Paciente
- ✅ Medico (mejora: CHOICES en tipo_contrato)
- ✅ ConsultaMedica
- ✅ Tratamiento
- ✅ Medicamento (mejora: CHOICES en via_administracion)
- ✅ RecetaMedica

### 4. Templates (CRUD fuera del admin)
- ✅ 6 templates genéricos reutilizables
- ✅ 56 vistas basadas en clases (CBV)
- ✅ Footer personalizado en todas las páginas

### 5. API REST
- ✅ 8 ViewSets con DRF
- ✅ 9 Serializers
- ✅ Filtros con django-filter
- ✅ Paginación configurada

### 6. Documentación de API
- ✅ Swagger UI en `/docs/`
- ✅ ReDoc en `/redoc/`
- ✅ API navegable de DRF
- ✅ Esquemas OpenAPI

### 7. Mejoras
- ✅ CHOICES en Medico.tipo_contrato
- ✅ CHOICES en Medicamento.via_administracion
- ✅ Tabla adicional: Aseguradora

### 8. Fixtures
- ✅ 58 objetos de datos de prueba
- ✅ Datos realistas y relacionados

### 9. Tests
- ✅ 19 tests unitarios
- ✅ Cobertura de modelos y vistas

### 10. Filtros y Búsquedas
- ✅ **API REST:** django-filters (6 FilterSets personalizados)
- ✅ **Vistas HTML:** Búsqueda por campos clave en todas las listas
- ✅ Paginación (10 registros por página)
- ✅ SearchFilter de DRF en API

### 11. Comentarios
- ✅ Bloques de comentarios en todos los archivos
- ✅ Información del proyecto y autor

---

## 📦 Dependencias

```txt
Django==4.2.7
djangorestframework==3.14.0
psycopg2-binary==2.9.9
django-filter==23.3
drf-yasg==1.21.7
python-decouple==3.8
django-cors-headers==4.3.0
django-extensions==3.2.3
coverage==7.3.2
```

---

## 🛠️ Comandos Útiles

### Ejecutar tests
```powershell
python manage.py test clinica --verbosity=2
```

### Cargar datos de prueba
```powershell
python manage.py loaddata clinica/fixtures/initial_data.json
```

### Crear superusuario
```powershell
python manage.py createsuperuser
```

### Migraciones
```powershell
python manage.py makemigrations
python manage.py migrate
```

---

## 📁 Estructura del Proyecto

```
EVA2_Backend/
├── eva2/                      # Entorno virtual
├── salud_vital/               # Proyecto Django
│   ├── settings.py           # Configuración
│   ├── urls.py               # URLs principales
│   └── wsgi.py               # WSGI config
├── clinica/                   # Aplicación principal
│   ├── models.py             # 8 modelos
│   ├── views.py              # 56 vistas CBV
│   ├── forms.py              # 8 formularios
│   ├── serializers.py        # 9 serializers
│   ├── api_views.py          # 8 ViewSets
│   ├── filters.py            # 6 FilterSets
│   ├── urls.py               # URLs HTML
│   ├── api_urls.py           # URLs API
│   ├── admin.py              # Admin config
│   ├── tests.py              # Tests unitarios
│   ├── templates/            # Templates HTML
│   │   └── clinica/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── list_generic.html
│   │       ├── form_generic.html
│   │       ├── detail_generic.html
│   │       └── confirm_delete.html
│   └── fixtures/
│       └── initial_data.json # 58 objetos
├── manage.py
├── requirements.txt
├── .env
└── README.md
```

---

## 🎯 Footer del Proyecto

Todas las páginas incluyen:
```
👤 Mabel Blasi | 🎓 Sección: AP-172-N4
📅 Año 2025 | 💻 Proyecto EVA2 Backend
```

---

**Desarrollado por Mabel Blasi - Sección AP-172-N4 - 2025**
