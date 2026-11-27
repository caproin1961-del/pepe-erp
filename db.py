# -*- coding: utf-8 -*-
"""
db.py - Conexión centralizada a SQLite para PEPE ERP.

Todos los módulos deben importar de acá en vez de abrir conexiones directamente.
Así, si cambia la ruta de la base o los parámetros de conexión, solo se modifica esto.
"""
import sqlite3
from rutas import RUTA_BASE_DATOS


def conectar(timeout=15):
    """Abre una conexión a la base de datos principal.
    
    Args:
        timeout: Segundos para esperar si la base está bloqueada (default: 15)
    
    Returns:
        sqlite3.Connection: Conexión lista para usar.
    """
    conn = sqlite3.connect(RUTA_BASE_DATOS, timeout=timeout)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def conectar_raw(timeout=15):
    """Conexión sin row_factory (para operaciones simples).
    
    Args:
        timeout: Segundos para esperar si la base está bloqueada (default: 15)
    
    Returns:
        sqlite3.Connection: Conexión sin row_factory.
    """
    conn = sqlite3.connect(RUTA_BASE_DATOS, timeout=timeout)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def cerrar(conn):
    """Cierra una conexión de forma segura."""
    if conn:
        try:
            conn.close()
        except Exception:
            pass


if __name__ == "__main__":
    # Prueba rápida
    try:
        conn = conectar()
        print(f"✅ Conexión exitosa a: {RUTA_BASE_DATOS}")
        
        # Listar tablas
        tablas = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
        ).fetchall()
        
        print(f"\n📋 Tablas encontradas ({len(tablas)}):")
        for t in tablas:
            print(f"  - {t[0]}")
        
        cerrar(conn)
    except Exception as e:
        print(f"❌ Error: {e}")
