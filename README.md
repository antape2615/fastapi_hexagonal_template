# FastAPI Hexagonal Architecture Template

Una base robusta y escalable para construir APIs con Python, FastAPI y arquitectura hexagonal simplificada

## 🏗️ Arquitectura

Este proyecto implementa una arquitectura hexagonal simplificada que separa claramente las responsabilidades en diferentes capas, eliminando la complejidad innecesaria:

```
src/
├── domain/                 # Capa de dominio (núcleo del negocio)
│   ├── entities/          # Entidades del dominio
│   ├── exceptions/        # Excepciones del dominio
│   └── repositories/      # Interfaces de repositorio
├── application/           # Capa de aplicación
│   └── user_service.py    # Servicios de aplicación (casos de uso integrados)
├── infrastructure/        # Capa de infraestructura
│   ├── database/         # Configuración de base de datos
│   └── repositories/     # Implementaciones de repositorios
├── presentation/          # Capa de presentación
│   ├── api/              # Configuración de FastAPI
│   ├── controllers/      # Controladores HTTP
│   └── schemas/          # Esquemas Pydantic
└── shared/               # Utilidades compartidas
    ├── config/           # Configuración
    ├── utils/            # Utilidades
    └── container.py      # Inyección de dependencias
```

## 🚀 Características

- **Arquitectura Hexagonal Simplificada**: Separación clara de responsabilidades sin complejidad innecesaria
- **FastAPI**: Framework moderno y rápido para APIs
- **SQLAlchemy**: ORM robusto con soporte para PostgreSQL
- **Base de Datos Existente**: Trabaja con base de datos preexistente
- **Pydantic**: Validación y serialización de datos
- **Dependency Injection**: Inyección de dependencias con `dependency-injector`
- **Logging Estructurado**: Logging con `structlog`
- **Testing**: Configuración para pruebas unitarias e integración
- **Type Hints**: Tipado estático completo
- **CORS**: Configuración de CORS
- **Documentación Automática**: Swagger/OpenAPI automático
- **Sin Puertos**: Arquitectura simplificada sin la complejidad de puertos y adaptadores

## 📋 Requisitos

- Python 3.11+
- PostgreSQL 12+
- pip

## 🛠️ Instalación

1. **Clonar el repositorio:**
```bash
git clone <repository-url>
cd python_fastapi_template_hexagonal
```

2. **Crear entorno virtual:**
```bash
python -m venv venv ó python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno:**
```bash
cp env.example .env
# Editar .env con tus configuraciones
```

### Ejecutar la aplicación:

```bash
python main.py
```

O con uvicorn directamente:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Documentación de la API:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🧹 Limpieza de Caché

El proyecto incluye un script para limpiar automáticamente el caché de Python:

```bash
# Limpiar caché del proyecto
./scripts/clean_cache.sh
```

Este script elimina:
- Carpetas `__pycache__`
- Archivos `.pyc` y `.pyo`
- Carpetas `.egg-info`
- Caché de pytest
- Archivos de cobertura

## 📚 Endpoints Disponibles

### Usuarios

- `POST /api/v1/users/` - Crear usuario
- `GET /api/v1/users/{user_id}` - Obtener usuario por ID
- `GET /api/v1/users/` - Listar usuarios (con paginación)
- `PUT /api/v1/users/{user_id}` - Actualizar usuario
- `DELETE /api/v1/users/{user_id}` - Eliminar usuario
- `PATCH /api/v1/users/{user_id}/activate` - Activar usuario
- `PATCH /api/v1/users/{user_id}/deactivate` - Desactivar usuario

### Salud

- `GET /health` - Verificación de salud de la aplicación

## 🧪 Testing

```bash
# Ejecutar todas las pruebas
pytest

# Ejecutar con cobertura
pytest --cov=src

# Ejecutar pruebas específicas
pytest tests/unit/
pytest tests/integration/
```

## 🔧 Configuración

Las configuraciones se manejan a través de variables de entorno. Ver `env.example` para todas las opciones disponibles.

### Variables principales:

- `DATABASE_URL`: URL de conexión a PostgreSQL
- `SECRET_KEY`: Clave secreta para JWT
- `DEBUG`: Modo debug (True/False)
- `ENVIRONMENT`: Entorno (development/production)

## 🏛️ Principios de Arquitectura

### 1. **Separación de Responsabilidades**
- **Dominio**: Lógica de negocio pura, sin dependencias externas
- **Aplicación**: Servicios que orquestan la lógica de negocio
- **Infraestructura**: Detalles técnicos (BD, APIs externas)
- **Presentación**: Interfaz HTTP

### 2. **Inversión de Dependencias**
- Las capas internas no dependen de las externas
- Se usan interfaces de repositorio para desacoplar implementaciones

### 3. **Testabilidad**
- Cada capa se puede probar independientemente
- Fácil mock de dependencias externas

### 4. **Escalabilidad**
- Fácil agregar nuevos servicios
- Fácil cambiar implementaciones de infraestructura

### 5. **Simplicidad**
- Arquitectura simplificada sin puertos innecesarios
- Menos capas = menos complejidad
- Más fácil de entender y mantener


