# app/core/combat.py
"""
Motor de combate por rondas para la simulación de batallas entre personajes.

La batalla se desarrolla en un máximo de MAX_RONDAS rondas. En cada ronda,
cada personaje ataca al otro y recibe daño. El combate termina anticipadamente
si alguno de los combatientes queda con HP en cero o menos antes de que se
agoten todas las rondas.

──────────────────────────────────────────────
Lógica de combate (fórmulas propias):
──────────────────────────────────────────────

HP BASE
  hp = 100 + fuerza * 2 + conocimiento

DAÑO FÍSICO
  daño_base = fuerza * 1.8
  Se aplica evasión del defensor: si un número aleatorio entre 0 y 1
  es menor que la probabilidad de evasión, el golpe falla.
  prob_evasion = agilidad / (agilidad + 30)

DAÑO MÁGICO
  daño_magico = magia * 1.4 + variación_aleatoria (±20% de magia)
  La magia nunca puede esquivarse; siempre impacta.

BONUS DE CONOCIMIENTO
  Cada 10 puntos de conocimiento otorgan un +5% al daño total generado
  en esa ronda (bono estratégico).

CLASE DE PERSONAJE (derivada automáticamente)
  Se determina según cuál estadística es dominante:
    - fuerza > magia  y  fuerza > agilidad  → Guerrero
    - magia > fuerza  y  magia > agilidad   → Mago
    - agilidad > fuerza y agilidad > magia  → Explorador
    - empate entre dos o más               → Híbrido

RESULTADO FINAL
  Si un combatiente pierde todos los HP, pierde.
  Si ambos siguen vivos al terminar las rondas, gana quien tenga más HP.
  Si los HP finales son iguales, es empate.
"""

import random
from typing import Any, Dict

MAX_RONDAS = 5


def _clase_personaje(p: Dict[str, Any]) -> str:
    """Deduce la clase del personaje según su estadística dominante."""
    f, a, m = p["fuerza"], p["agilidad"], p["magia"]
    dominante = max(f, a, m)
    nombres = ["Guerrero", "Explorador", "Mago"]
    valores = [f, a, m]
    lideres = [nombre for nombre, val in zip(nombres, valores) if val == dominante]
    return lideres[0] if len(lideres) == 1 else "Híbrido"


def _hp_inicial(p: Dict[str, Any]) -> int:
    """Calcula los puntos de vida iniciales del personaje."""
    return 100 + p["fuerza"] * 2 + p["conocimiento"]


def _prob_evasion(agilidad: int) -> float:
    """Probabilidad de esquivar un ataque físico, acotada entre 0 y ~0.77."""
    return agilidad / (agilidad + 30)


def _danio_fisico(atacante: Dict[str, Any], defensor: Dict[str, Any]):
    """
    Calcula el daño físico de un golpe.
    Retorna (daño_real, nota_de_ronda).
    Si el defensor esquiva, el daño es 0.
    """
    prob = _prob_evasion(defensor["agilidad"])
    if random.random() < prob:
        return 0.0, f"{defensor['nombre']} esquivó el golpe físico"
    golpe = round(atacante["fuerza"] * 1.8, 2)
    return golpe, f"{atacante['nombre']} conectó un golpe físico de {golpe}"


def _danio_magico(atacante: Dict[str, Any]):
    """Calcula el daño mágico; siempre impacta al defensor."""
    variacion = random.uniform(-atacante["magia"] * 0.2, atacante["magia"] * 0.2)
    golpe = round(atacante["magia"] * 1.4 + variacion, 2)
    return golpe, f"{atacante['nombre']} lanzó un hechizo de {golpe}"


def _bonus_conocimiento(conocimiento: int, danio_total: float) -> float:
    """Aplica el bonus estratégico por conocimiento al daño total."""
    multiplicador = 1 + (conocimiento // 10) * 0.05
    return round(danio_total * multiplicador, 2)


def simular_batalla(p1: Dict[str, Any], p2: Dict[str, Any]) -> Dict[str, Any]:
    """
    Ejecuta la batalla por rondas y devuelve un dict con:
      - ganador: nombre del ganador o "Empate"
      - hp_final: HP restante de cada combatiente al terminar
      - clases: clase deducida de cada personaje
      - rondas: lista de eventos por ronda
      - resumen: texto descriptivo del resultado
    """
    hp = {p1["nombre"]: _hp_inicial(p1), p2["nombre"]: _hp_inicial(p2)}
    hp_inicio = dict(hp)
    clases = {p1["nombre"]: _clase_personaje(p1), p2["nombre"]: _clase_personaje(p2)}
    registro_rondas = []

    for ronda_num in range(1, MAX_RONDAS + 1):
        eventos = []

        for atacante, defensor in [(p1, p2), (p2, p1)]:
            if hp[defensor["nombre"]] <= 0:
                break

            d_fis, nota_fis = _danio_fisico(atacante, defensor)
            d_mag, nota_mag = _danio_magico(atacante)
            danio_bruto = d_fis + d_mag
            danio_final = _bonus_conocimiento(atacante["conocimiento"], danio_bruto)

            hp[defensor["nombre"]] = max(0, hp[defensor["nombre"]] - danio_final)
            eventos.append({
                "atacante": atacante["nombre"],
                "defensor": defensor["nombre"],
                "golpe_fisico": nota_fis,
                "golpe_magico": nota_mag,
                "danio_total": danio_final,
                "hp_restante_defensor": hp[defensor["nombre"]],
            })

        registro_rondas.append({"ronda": ronda_num, "eventos": eventos})

        # Terminación anticipada si alguno cae
        if any(v <= 0 for v in hp.values()):
            break

    # Determinar ganador
    hp1, hp2 = hp[p1["nombre"]], hp[p2["nombre"]]
    if hp1 > hp2:
        ganador = p1["nombre"]
        resumen = f"¡{p1['nombre']} resultó victorioso con {hp1} HP restantes!"
    elif hp2 > hp1:
        ganador = p2["nombre"]
        resumen = f"¡{p2['nombre']} resultó victorioso con {hp2} HP restantes!"
    else:
        ganador = "Empate"
        resumen = "La batalla terminó en empate. Ambos guerreros permanecen de pie."

    return {
        "ganador": ganador,
        "clases": clases,
        "hp_inicial": hp_inicio,
        "hp_final": hp,
        "rondas_disputadas": len(registro_rondas),
        "rondas": registro_rondas,
        "resumen": resumen,
    }
