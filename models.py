personajes = {}
contador_id = 1

CLASES_POR_STAT = {
    "fuerza": "Guerrero",
    "agilidad": "Explorador",
    "magia": "Hechicero",
    "conocimiento": "Sabio"
}


def deducir_clase(datos):
    stats = {k: datos.get(k, 10) for k in ["fuerza", "agilidad", "magia", "conocimiento"]}
    stat_dominante = max(stats, key=stats.get)
    return CLASES_POR_STAT[stat_dominante]


def crear_personaje(datos):
    global contador_id

    personaje = {
        "id": contador_id,
        "nombre": datos["nombre"],
        "color_piel": datos["color_piel"],
        "raza": datos["raza"],
        "clase": deducir_clase(datos),
        "fuerza": datos.get("fuerza", 10),
        "agilidad": datos.get("agilidad", 10),
        "magia": datos.get("magia", 10),
        "conocimiento": datos.get("conocimiento", 10),
    }

    personajes[contador_id] = personaje
    contador_id += 1
    return personaje


def obtener_todos():
    return list(personajes.values())


def obtener_por_id(pid):
    return personajes.get(pid)


def actualizar_personaje(pid, datos):
    if pid not in personajes:
        return None
    p = personajes[pid]
    campos = ["nombre", "color_piel", "raza", "fuerza", "agilidad", "magia", "conocimiento"]
    for campo in campos:
        if campo in datos:
            p[campo] = datos[campo]
    # Recalcular clase si se actualizó alguna estadística
    p["clase"] = deducir_clase(p)
    return p


def eliminar_personaje(pid):
    if pid in personajes:
        del personajes[pid]
        return True
    return False
