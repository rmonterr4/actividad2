# app/routes/batalla.py
"""
Blueprint de Flask para la simulación de batallas entre personajes.

Endpoint:
  POST /batalla  → Enfrenta dos personajes e informa el resultado detallado

El endpoint valida que ambos IDs sean distintos y correspondan a personajes
registrados, luego delega la simulación al motor de combate en 'combat.py'.
"""

from flask import Blueprint, request, jsonify
from app.core import database, combat

batalla_bp = Blueprint("batalla", __name__, url_prefix="/batalla")


@batalla_bp.post("")
def iniciar_batalla():
    """
    Simula una batalla por rondas entre dos personajes registrados.

    Cuerpo esperado (JSON):
      {
        "id_personaje_1": <int>,
        "id_personaje_2": <int>
      }

    El resultado incluye:
      - ganador / empate
      - clase deducida de cada personaje
      - HP inicial y final de cada combatiente
      - número de rondas disputadas
      - registro ronda por ronda con cada golpe
      - resumen narrativo del combate
    """
    datos = request.get_json(silent=True)
    if not datos:
        return jsonify({"error": "El cuerpo de la petición debe ser JSON válido."}), 400

    # Validar presencia de los dos IDs
    if "id_personaje_1" not in datos or "id_personaje_2" not in datos:
        return jsonify({"error": "Debes enviar 'id_personaje_1' e 'id_personaje_2'."}), 400

    try:
        id1 = int(datos["id_personaje_1"])
        id2 = int(datos["id_personaje_2"])
    except (TypeError, ValueError):
        return jsonify({"error": "Los IDs deben ser números enteros."}), 400

    # Un personaje no puede enfrentarse a sí mismo
    if id1 == id2:
        return jsonify({"error": "Un personaje no puede batallar contra sí mismo."}), 400

    p1 = database.find_by_id(id1)
    p2 = database.find_by_id(id2)

    if p1 is None:
        return jsonify({"error": f"No existe un personaje con ID {id1}."}), 404
    if p2 is None:
        return jsonify({"error": f"No existe un personaje con ID {id2}."}), 404

    resultado = combat.simular_batalla(p1, p2)
    return jsonify(resultado), 200
