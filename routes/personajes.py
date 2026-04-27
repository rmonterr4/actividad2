from flask import Blueprint, request, jsonify
import models

personajes_bp = Blueprint("personajes", __name__)

CAMPOS_REQUERIDOS = ["nombre", "color_piel", "raza"]
STATS = ["fuerza", "agilidad", "magia", "conocimiento"]


# POST /personajes — Crear personaje
@personajes_bp.route("/personajes", methods=["POST"])
def crear():
    datos = request.get_json()

    if not datos:
        return jsonify({"error": "El cuerpo debe ser JSON válido"}), 400

    for campo in CAMPOS_REQUERIDOS:
        if campo not in datos or not str(datos[campo]).strip():
            return jsonify({"error": f"El campo '{campo}' es obligatorio"}), 400

    for stat in STATS:
        if stat in datos:
            try:
                valor = int(datos[stat])
                if not (1 <= valor <= 100):
                    return jsonify({"error": f"'{stat}' debe estar entre 1 y 100"}), 400
                datos[stat] = valor
            except (TypeError, ValueError):
                return jsonify({"error": f"'{stat}' debe ser un número entero"}), 400

    personaje = models.crear_personaje(datos)
    return jsonify(personaje), 201


# GET /personajes — Listar todos
@personajes_bp.route("/personajes", methods=["GET"])
def listar():
    return jsonify(models.obtener_todos()), 200


# GET /personajes/<id> — Consultar por ID
@personajes_bp.route("/personajes/<int:pid>", methods=["GET"])
def obtener(pid):
    personaje = models.obtener_por_id(pid)
    if not personaje:
        return jsonify({"error": "Personaje no encontrado"}), 404
    return jsonify(personaje), 200


# PUT /personajes/<id> — Actualizar personaje
@personajes_bp.route("/personajes/<int:pid>", methods=["PUT"])
def actualizar(pid):
    datos = request.get_json()
    if not datos:
        return jsonify({"error": "El cuerpo debe ser JSON válido"}), 400

    for stat in STATS:
        if stat in datos:
            try:
                valor = int(datos[stat])
                if not (1 <= valor <= 100):
                    return jsonify({"error": f"'{stat}' debe estar entre 1 y 100"}), 400
                datos[stat] = valor
            except (TypeError, ValueError):
                return jsonify({"error": f"'{stat}' debe ser un número entero"}), 400

    personaje = models.actualizar_personaje(pid, datos)
    if not personaje:
        return jsonify({"error": "Personaje no encontrado"}), 404
    return jsonify(personaje), 200


# DELETE /personajes/<id> — Eliminar personaje
@personajes_bp.route("/personajes/<int:pid>", methods=["DELETE"])
def eliminar(pid):
    eliminado = models.eliminar_personaje(pid)
    if not eliminado:
        return jsonify({"error": "Personaje no encontrado"}), 404
    return jsonify({"mensaje": "Personaje eliminado correctamente"}), 200
