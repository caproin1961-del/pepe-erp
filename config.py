# -*- coding: utf-8 -*-
"""
config.py - Configuración central del PEPE ERP.

Acá van todos los valores que antes estaban dispersos en sistema_a.py
y otros módulos. Así, si querés cambiar un color, una URL o un parámetro,
lo hacés en un solo lugar.
"""

# ============================================================
# COLORES DE LA INTERFAZ
# ============================================================
COLOR_FONDO = "#F2F4F7"
COLOR_TITULO = "#1F2937"
COLOR_BOTON = "#2563EB"
COLOR_BOTON2 = "#374151"
COLOR_VERDE = "#16A34A"
COLOR_ROJO = "#DC2626"
COLOR_AMARILLO = "#F59E0B"
COLOR_NARANJA = "#B45309"
COLOR_AZUL = "#1D4ED8"

# Colores específicos de la pantalla de ventas
COLOR_VENTA_FONDO = "#FFFFFF"
COLOR_VENTA_TITULO = "#111111"
COLOR_VENTA_BOTON = "#16A34A"

# ============================================================
# URLs EXTERNAS
# ============================================================
URL_PYTHONANYWHERE_BUSCAR = "https://PierrePirsh.pythonanywhere.com/buscar"
URL_PYTHONANYWHERE_ULTIMO_CODIGO = "https://PierrePirsh.pythonanywhere.com/ultimo_codigo"

URL_SEPA_CATALOGO = (
    "https://datos.produccion.gob.ar/api/3/action/"
    "package_show?id=sepa-precios"
)

URL_OPEN_FOOD_FACTS = "https://world.openfoodfacts.org/api/v2/product"
URL_OPEN_PRICES = "https://prices.openfoodfacts.org/api/v1/prices"

# ============================================================
# PARÁMETROS DE SEPA
# ============================================================
DESCARGA_SEPA_AUTOMATICA = False
DIAS_ACTUALIZACION_SEPA = 30
MINIMO_PRODUCTOS_SEPA = 1000

# ============================================================
# PARÁMETROS DE VENTAS
# ============================================================
INTERVALO_PUENTE_CELULAR = 0.5  # segundos

MEDIOS_PAGO = ("Efectivo", "Transferencia", "Naranja", "Débito", "Crédito", "QR")
MEDIOS_A_VERIFICAR = ("Transferencia", "QR")

# ============================================================
# IMPRESIÓN
# ============================================================
ANCHO_TICKET_58MM = 32
ANCHO_TICKET_80MM = 48

# ============================================================
# USUARIOS
# ============================================================
CLAVE_INICIAL_ADMIN = "1234"  # Solo para la primera vez; se cambia desde Personas
USUARIO_INICIAL = "admin"
NOMBRE_INICIAL = "Administrador"
