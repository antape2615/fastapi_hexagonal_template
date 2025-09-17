#!/bin/bash
# Script para iniciar el proyecto completo

set -e

echo "🚀 Iniciando FastAPI Hexagonal Template..."

# Verificar si el entorno virtual existe
if [ ! -d "venv" ]; then
    echo "❌ Entorno virtual no encontrado. Ejecutando setup..."
    ./setup.sh
fi

# Activar entorno virtual
echo "🔧 Activando entorno virtual..."
source venv/bin/activate

# Verificar si Docker está disponible
if command -v docker &> /dev/null && command -v docker-compose &> /dev/null; then
    echo "🐳 Docker encontrado - iniciando base de datos..."
    
    # Verificar si la base de datos ya está corriendo
    if ! docker-compose ps postgres | grep -q "Up"; then
        echo "📊 Levantando PostgreSQL con Docker..."
        docker-compose up -d postgres
        
        # Esperar a que la base de datos esté lista
        echo "⏳ Esperando a que la base de datos esté lista..."
        sleep 10
    else
        echo "✅ Base de datos ya está corriendo"
    fi
    
    # Verificar conexión
    echo "🔍 Verificando conexión a la base de datos..."
    if python scripts/check_db.py; then
        echo "✅ Conexión a base de datos exitosa"
    else
        echo "❌ Error conectando a la base de datos"
        exit 1
    fi
else
    echo "⚠️  Docker no encontrado - asumiendo que PostgreSQL está configurado localmente"
    echo "🔍 Verificando conexión a la base de datos..."
    if ! python scripts/check_db.py; then
        echo "❌ No se pudo conectar a la base de datos"
        echo "   Configura PostgreSQL o instala Docker"
        exit 1
    fi
fi

# Iniciar la aplicación
echo "🚀 Iniciando aplicación FastAPI..."
echo "📚 Documentación disponible en: http://localhost:8000/docs"
echo "🛑 Presiona Ctrl+C para detener"
echo ""

python main.py
