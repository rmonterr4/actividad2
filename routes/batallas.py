from flask import Blueprint, request, jsonify
import models
import random

batallas_bp = Blueprint("batallas", __name__)

# cada raza tiene mayor resistencia a ciertos ataques
RESISTENCIAS_RAZA = {
    "Orco":    {"fuerza": 1.3, "agilidad": 0.8, "magia": 0.9, "conocimiento": 1.0},
    "Elfo":    {"fuerza": 0.8, "agilidad": 1.3, "magia": 1.2, "conocimiento": 1.1},
    "Humano":  {"fuerza": 1.0, "agilidad": 1.0, "magia": 1.0, "conocimiento": 1.2},
    "Enano":   {"fuerza": 1.2, "agilidad": 0.9, "magia": 0.8, "conocimiento": 1.3},
    "Demonio": {"fuerza": 1.1, "agilidad": 1.1, "magia": 1.3, "conocimiento": 0.9},
}

RESISTENCIA_DEFAULT = {"fuerza": 1.0, "agilidad": 1.0, "magia": 1.0, "conocimiento": 1.0}

def obtener_resistencia(raza):
    """Retorna el mapa de multiplicadores de la raza, o el default si no está registrada."""
    return RESISTENCIAS_RAZA.get(raza, RESISTENCIA_DEFAULT)


def calcular_poder(p):
    """
    Fórmula de poder basada en estadísticas y clase del personaje. (para más información dirigirse a "DOCUMENTACION.md")
    """
    resistencia = obtener_resistencia(p["raza"])

    golpe_fisico = p["fuerza"] * 1.6 * resistencia["fuerza"]
    ventaja_velocidad = p["agilidad"] * 1.0 * resistencia["agilidad"]
    variacion_magica = random.uniform(-p["magia"] * 0.15, p["magia"] * 0.15)
    ataque_magico = (p["magia"] * 1.3 + variacion_magica) * resistencia["magia"]
    bonus_estrategia = p["conocimiento"] * 1.1 * resistencia["conocimiento"]

    poder_total = golpe_fisico + ventaja_velocidad + ataque_magico + bonus_estrategia
    return round(poder_total, 2)


def descripcion_clase(nombre, clase, poder):
    """Genera un mensaje de combate según la clase deducida del personaje."""
    mensajes = {
        "Guerrero":   f"⚔️  {nombre} carga con fuerza bruta ({clase}) — poder: {poder}",
        "Explorador": f"🏹 {nombre} ataca con precisión y velocidad ({clase}) — poder: {poder}",
        "Hechicero":  f"🔮 {nombre} lanza conjuros devastadores ({clase}) — poder: {poder}",
        "Sabio":      f"📖 {nombre} aplica estrategia superior ({clase}) — poder: {poder}",
    }
    return mensajes.get(clase, f"⚡ {nombre} ({clase}) — poder: {poder}")


@batallas_bp.route("/batalla", methods=["POST"])
def batalla():
    datos = request.get_json()

    if not datos or "id1" not in datos or "id2" not in datos:
        return jsonify({"error": "Debes enviar 'id1' e 'id2'"}), 400

    if datos["id1"] == datos["id2"]:
        return jsonify({"error": "Un personaje no puede batallar contra sí mismo"}), 400

    p1 = models.obtener_por_id(datos["id1"])
    p2 = models.obtener_por_id(datos["id2"])

    if not p1:
        return jsonify({"error": f"Personaje con id {datos['id1']} no encontrado"}), 404
    if not p2:
        return jsonify({"error": f"Personaje con id {datos['id2']} no encontrado"}), 404

    poder1 = calcular_poder(p1)
    poder2 = calcular_poder(p2)

    # Determinar ganador
    if poder1 > poder2:
        ganador = p1["nombre"]
        resumen = f"{p1['nombre']} dominó el combate con su estilo de {p1['clase']}."
    elif poder2 > poder1:
        ganador = p2["nombre"]
        resumen = f"{p2['nombre']} salió victorioso gracias a su ventaja como {p2['clase']}."
    else:
        ganador = "Empate"
        resumen = "Ambos guerreros se igualaron en poder. Sin ganador."

    return jsonify({
        "ganador": ganador,
        "resumen": resumen,
        "estilo_de_combate": {
            p1["nombre"]: descripcion_clase(p1["nombre"], p1["clase"], poder1),
            p2["nombre"]: descripcion_clase(p2["nombre"], p2["clase"], poder2),
        },
        "puntajes": {
            p1["nombre"]: poder1,
            p2["nombre"]: poder2,
        },
        "detalle": {
            p1["nombre"]: {
                "raza": p1["raza"],
                "clase": p1["clase"],
                "fuerza": p1["fuerza"],
                "agilidad": p1["agilidad"],
                "magia": p1["magia"],
                "conocimiento": p1["conocimiento"],
            },
            p2["nombre"]: {
                "raza": p2["raza"],
                "clase": p2["clase"],
                "fuerza": p2["fuerza"],
                "agilidad": p2["agilidad"],
                "magia": p2["magia"],
                "conocimiento": p2["conocimiento"],
            },
        },
    }), 200
