# app/routes/personajes.py
"""
Blueprint de Flask para la gestión CRUD de personajes.

Endpoints disponibles:
  POST   /personajes          → Crear un nuevo personaje
  GET    /personajes          → Listar todos los personajes
  GET    /personajes/<pid>    → Obtener un personaje por su ID
  PATCH  /personajes/<pid>    → Actualizar parcialmente un personaje
  DELETE /personajes/<pid>    → Eliminar un personaje

Cada función de ruta delega la lógica de datos al módulo 'database'
y la validación al módulo 'validacion', manteniendo el router limpio
y enfocado únicamente en la capa HTTP.
"""

from flask import Blueprint, request, jsonify
from app.core import database, validacion

personajes_bp = Blueprint("personajes", __name__, url_prefix="/personajes")


@personajes_bp.post("")
def crear_personaje():
    """
    Registra un nuevo personaje en el sistema.
    Los campos nombre, color_piel y raza son obligatorios.
    Las estadísticas (fuerza, agilidad, magia, conocimiento) son opcionales
    y toman el valor 10 por defecto si no se envían.
    """
    datos = request.get_json(silent=True)
    if not datos:
        return jsonify({"error": "El cuerpo de la petición debe ser JSON válido."}), 400

    limpio, errores = validacion.validar_personaje_entrada(datos)
    if errores:
        return jsonify({"errores": errores}), 400

    guardado = database.insert(limpio)
    return jsonify(guardado), 201


@personajes_bp.get("")
def listar_personajes():
    """Retorna la lista completa de personajes registrados en el sistema."""
    return jsonify(database.find_all()), 200


@personajes_bp.get("/<int:pid>")
def obtener_personaje(pid: int):
    """
    Busca y retorna un personaje según su ID.
    Retorna HTTP 404 si el ID no corresponde a ningún personaje registrado.
    """
    personaje = database.find_by_id(pid)
    if personaje is None:
        return jsonify({"error": f"No existe un personaje con ID {pid}."}), 404
    return jsonify(personaje), 200


@personajes_bp.patch("/<int:pid>")
def actualizar_personaje(pid: int):
    """
    Actualiza parcialmente un personaje existente.
    Solo se modifican los campos incluidos en el cuerpo de la petición;
    los campos omitidos conservan su valor previo.
    Requiere al menos un campo válido en el payload.
    """
    datos = request.get_json(silent=True)
    if not datos:
        return jsonify({"error": "El cuerpo de la petición debe ser JSON válido."}), 400

    limpio, errores = validacion.validar_actualizacion(datos)
    if errores:
        return jsonify({"errores": errores}), 400

    if not limpio:
        return jsonify({"error": "Debes enviar al menos un campo válido para actualizar."}), 400

    actualizado = database.update(pid, limpio)
    if actualizado is None:
        return jsonify({"error": f"No existe un personaje con ID {pid}."}), 404

    return jsonify(actualizado), 200


@personajes_bp.delete("/<int:pid>")
def eliminar_personaje(pid: int):
    """
    Elimina permanentemente un personaje del sistema.
    Retorna un mensaje de confirmación si la operación fue exitosa.
    """
    eliminado = database.delete(pid)
    if not eliminado:
        return jsonify({"error": f"No existe un personaje con ID {pid}."}), 404

    return jsonify({"mensaje": f"El personaje con ID {pid} fue eliminado exitosamente."}), 200
