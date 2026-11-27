# -*- coding: utf-8 -*-
"""
rutas.py - Rutas centralizadas del proyecto PEPE ERP.

Todos los módulos deben importar de acá en vez de calcular rutas a mano.
Así, si movés la carpeta del proyecto, solo se cambia esto.
"""
import os
import sys


def _carpeta_proyecto():
    """Devuelve la carpeta donde vive el proyecto.

    Si está compilado con PyInstaller, usa la carpeta del .exe.
    Si se ejecuta desde el código fuente, usa la carpeta del archivo.
    """
    if getattr(sys, "frozen", False):
        # Compilado con PyInstaller
        return os.path.dirname(sys.executable)
    else:
        # Código fuente
        return os.path.dirname(os.path.abspath(__file__))


CARPETA_PROYECTO = _carpeta_proyecto()

# Base de datos principal
RUTA_BASE_DATOS = os.path.join(CARPETA_PROYECTO, "mibase.db")

# Archivos de configuración (NO se suben a GitHub)
RUTA_CONFIG_IMPRESION = os.path.join(CARPETA_PROYECTO, "impresion_config.json")
RUTA_ESTADO_SEPA = os.path.join(CARPETA_PROYECTO, "sepa_estado.json")

# Archivos de datos externos (NO se suben a GitHub)
RUTA_PRODUCTOS_CSV = os.path.join(CARPETA_PROYECTO, "productos.csv")
RUTA_PRODUCTOS_RESPALDO = os.path.join(CARPETA_PROYECTO, "productos_respaldo.csv")


def asegurar_carpeta(ruta):
    """Crea la carpeta si no existe."""
    os.makedirs(os.path.dirname(ruta), exist_ok=True)


if __name__ == "__main__":
    print(f"Carpeta del proyecto: {CARPETA_PROYECTO}")
    print(f"Base de datos: {RUTA_BASE_DATOS}")
    print(f"¿Existe la base? {os.path.isfile(RUTA_BASE_DATOS)}")
