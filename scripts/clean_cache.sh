#!/bin/bash

# Script para limpiar caché de Python del proyecto
# Uso: ./scripts/clean_cache.sh

echo "🧹 Limpiando caché de Python..."

# Eliminar carpetas __pycache__
echo "Eliminando carpetas __pycache__..."
find . -name "__pycache__" -type d -not -path "*/venv/*" -not -path "*/.venv/*" -exec rm -rf {} + 2>/dev/null || true

# Eliminar archivos .pyc y .pyo
echo "Eliminando archivos .pyc y .pyo..."
find . -name "*.pyc" -o -name "*.pyo" -not -path "*/venv/*" -not -path "*/.venv/*" -delete 2>/dev/null || true

# Eliminar carpetas .egg-info
echo "Eliminando carpetas .egg-info..."
find . -name "*.egg-info" -type d -exec rm -rf {} + 2>/dev/null || true

# Eliminar archivos de caché de pytest
echo "Eliminando caché de pytest..."
find . -name ".pytest_cache" -type d -exec rm -rf {} + 2>/dev/null || true

# Eliminar archivos de cobertura
echo "Eliminando archivos de cobertura..."
find . -name ".coverage" -delete 2>/dev/null || true
find . -name "htmlcov" -type d -exec rm -rf {} + 2>/dev/null || true

# Eliminar archivos .pyc en el directorio raíz
echo "Eliminando archivos .pyc del directorio raíz..."
rm -f *.pyc 2>/dev/null || true

echo "✅ Limpieza completada!"
echo "📁 Archivos de caché eliminados del proyecto (no del entorno virtual)"
