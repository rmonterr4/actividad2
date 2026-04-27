# app/core/validacion.py
"""
Módulo de validación de datos de entrada.

Reemplaza la funcionalidad de Pydantic para entornos sin ese paquete.
Provee funciones que verifican que los datos recibidos cumplan el esquema
esperado, retornando una lista de errores descriptivos.
"""

from typing import Any, Dict, List, Tuple


CAMPOS_REQUERIDOS_PERSONAJE = ["nombre", "color_piel", "raza"]
CAMPOS_OPCIONALES_STATS = ["fuerza", "agilidad", "magia", "conocimiento"]
DEFAULTS_STATS = {"fuerza": 10, "agilidad": 10, "magia": 10, "conocimiento": 10}


def validar_personaje_entrada(datos: Dict[str, Any]) -> Tuple[Dict[str, Any], List[str]]:
    """
    Valida los datos para crear un personaje.
    Retorna (datos_limpios, lista_de_errores).
    Si la lista de errores está vacía, los datos son válidos.
    """
    errores = []
    limpio = {}

    # Validar campos de texto obligatorios
    for campo in CAMPOS_REQUERIDOS_PERSONAJE:
        valor = datos.get(campo, "").strip()
        if not valor:
            errores.append(f"El campo '{campo}' es obligatorio y no puede estar vacío.")
        elif len(valor) < 2:
            errores.append(f"El campo '{campo}' debe tener al menos 2 caracteres.")
        elif len(valor) > 60:
            errores.append(f"El campo '{campo}' no puede superar los 60 caracteres.")
        else:
            limpio[campo] = valor

    # Validar estadísticas numéricas (opcionales, con default)
    for campo in CAMPOS_OPCIONALES_STATS:
        if campo in datos:
            try:
                valor = int(datos[campo])
                if not (1 <= valor <= 100):
                    errores.append(f"'{campo}' debe estar entre 1 y 100.")
                else:
                    limpio[campo] = valor
            except (TypeError, ValueError):
                errores.append(f"'{campo}' debe ser un número entero.")
        else:
            limpio[campo] = DEFAULTS_STATS[campo]

    return limpio, errores


def validar_actualizacion(datos: Dict[str, Any]) -> Tuple[Dict[str, Any], List[str]]:
    """
    Valida los datos para actualizar parcialmente un personaje.
    Solo verifica los campos presentes en el payload.
    """
    errores = []
    limpio = {}

    for campo in CAMPOS_REQUERIDOS_PERSONAJE:
        if campo in datos:
            valor = str(datos[campo]).strip()
            if len(valor) < 2:
                errores.append(f"'{campo}' debe tener al menos 2 caracteres.")
            elif len(valor) > 60:
                errores.append(f"'{campo}' no puede superar los 60 caracteres.")
            else:
                limpio[campo] = valor

    for campo in CAMPOS_OPCIONALES_STATS:
        if campo in datos:
            try:
                valor = int(datos[campo])
                if not (1 <= valor <= 100):
                    errores.append(f"'{campo}' debe estar entre 1 y 100.")
                else:
                    limpio[campo] = valor
            except (TypeError, ValueError):
                errores.append(f"'{campo}' debe ser un número entero.")

    return limpio, errores
