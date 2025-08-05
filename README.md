# Git Folder Inspector

Un script CLI en Python que analiza archivos en una carpeta de un repositorio Git, mostrando estadísticas detalladas sobre commits, autores y fechas de modificación.

## Características

- ✅ **Python puro**: No requiere librerías externas
- ✅ **Análisis completo**: Cuenta commits, identifica autores y fechas
- ✅ **Estadísticas resumidas**: Archivo más modificado, autor más frecuente, fecha global
- ✅ **Interfaz CLI**: Fácil de usar desde terminal
- ✅ **Manejo de errores**: Validaciones robustas

## Instalación

No requiere instalación. Solo asegúrate de tener Python 3.6+ y Git instalados.

## Uso

```bash
python git-folder-inspector.py <ruta_carpeta>
```

### Ejemplos

```bash
# Analizar una carpeta específica
python git-folder-inspector.py src/components

# Analizar el directorio actual
python git-folder-inspector.py .

# Analizar una subcarpeta
python git-folder-inspector.py docs/api
```

## Salida

El script muestra:

1. **Para cada archivo**:
   - Número de commits que lo modificaron
   - Último autor que lo modificó
   - Fecha del último cambio

2. **Resumen final**:
   - Archivo más modificado
   - Autor más frecuente
   - Fecha de último cambio global
   - Estadísticas adicionales

### Ejemplo de salida

```
Scanning files in: /path/to/src/components
------------------------------------------------------------
Button.jsx                    |  15 commits | John Doe           | 2024-01-15 14:30:22
Modal.jsx                     |   8 commits | Jane Smith         | 2024-01-10 09:15:45
utils/helpers.js              |  23 commits | John Doe           | 2024-01-12 16:20:10

============================================================
SUMMARY
============================================================
Most modified file: utils/helpers.js (23 commits)
Most frequent author: John Doe (2 files)
Global last change: 2024-01-15 14:30:22
Total files analyzed: 3
Total commits across all files: 46
Unique authors: 2
```

## Requisitos

- Python 3.6 o superior
- Git instalado y configurado
- Acceso a un repositorio Git

## Manejo de errores

El script incluye validaciones para:

- ✅ Verificar que la carpeta existe
- ✅ Confirmar que es un repositorio Git
- ✅ Manejar archivos sin commits
- ✅ Gestionar errores de comandos Git
- ✅ Mostrar mensajes de error claros

## Estructura del código

- `GitFolderInspector`: Clase principal que maneja toda la lógica
- `run_git_command()`: Ejecuta comandos Git de forma segura
- `scan_files()`: Analiza todos los archivos en la carpeta
- `print_summary()`: Muestra estadísticas resumidas

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT. 