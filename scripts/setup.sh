#!/bin/bash
# Script de configuración para el proyecto FastAPI Hexagonal

set -e  # Salir si hay algún error

echo "🚀 Configurando proyecto FastAPI Hexagonal..."

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 no está instalado. Por favor instala Python 3.11+"
    exit 1
fi

# Verificar versión de Python
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
REQUIRED_VERSION="3.11"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "❌ Se requiere Python $REQUIRED_VERSION o superior. Versión actual: $PYTHON_VERSION"
    exit 1
fi

echo "✅ Python $PYTHON_VERSION encontrado"

# Crear entorno virtual
echo "📦 Creando entorno virtual..."
python3 -m venv venv

# Activar entorno virtual
echo "🔧 Activando entorno virtual..."
source venv/bin/activate

# Actualizar pip
echo "⬆️  Actualizando pip..."
pip install --upgrade pip

# Instalar dependencias
echo "📚 Instalando dependencias..."
pip install --no-cache-dir -r requirements.txt

# Instalar dependencias de desarrollo
echo "🛠️  Instalando dependencias de desarrollo..."
pip install --no-cache-dir -e ".[dev]"

# Crear archivo .env si no existe
if [ ! -f .env ]; then
    echo "📝 Creando archivo .env desde env.example..."
    cp env.example .env
    echo "⚠️  IMPORTANTE: Edita el archivo .env con tus configuraciones reales"
else
    echo "✅ Archivo .env ya existe"
fi

# Verificar si Docker está disponible
if command -v docker &> /dev/null && command -v docker-compose &> /dev/null; then
    echo "🐳 Docker encontrado - puedes usar la base de datos con Docker"
    echo "   Comandos disponibles:"
    echo "     docker-compose up -d postgres    - Levantar PostgreSQL con Docker"
    echo "     docker-compose up -d pgadmin     - Levantar pgAdmin (interfaz web)"
    echo "     docker-compose down              - Detener base de datos"
else
    echo "⚠️  Docker no encontrado - necesitarás configurar PostgreSQL manualmente"
fi

# Verificar conexión a base de datos
echo "🔍 Verificando conexión a base de datos..."
if python scripts/check_db.py; then
    echo "✅ Conexión a base de datos exitosa"
else
    echo "⚠️  No se pudo conectar a la base de datos"
    echo "   Opciones:"
    echo "   1. Usar Docker: docker-compose up -d postgres"
    echo "   2. Configurar PostgreSQL manualmente"
fi

echo ""
echo "🎉 ¡Configuración completada!"
echo ""
echo "📋 Próximos pasos:"
echo "1. Edita el archivo .env con tus configuraciones"
echo "2. Activa el entorno virtual: source venv/bin/activate"
echo "3. Ejecuta la aplicación: python main.py"
echo "4. Visita http://localhost:8000/docs para ver la documentación"
echo ""
echo "🔧 Comandos útiles:"
echo "  python main.py     - Ejecutar la aplicación"
echo "  pytest            - Ejecutar tests"
echo "  python scripts/check_db.py - Verificar base de datos"
