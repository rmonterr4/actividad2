# app/core/database.py
"""
Módulo de almacenamiento en memoria.

Actúa como capa de persistencia durante la ejecución del servidor.
Usa un diccionario indexado por ID entero y un contador autoincrementable
para asignar identificadores únicos a cada personaje registrado.

Al no depender de ningún framework, esta capa es completamente intercambiable:
reemplazar el diccionario por llamadas a SQLAlchemy o cualquier ORM no
requiere modificar los routers ni los esquemas.
"""

from typing import Dict, Any, List, Optional

_storage: Dict[int, Dict[str, Any]] = {}
_next_id: int = 1


def next_id() -> int:
    """Retorna el próximo ID disponible e incrementa el contador interno."""
    global _next_id
    current = _next_id
    _next_id += 1
    return current


def insert(record: Dict[str, Any]) -> Dict[str, Any]:
    """Inserta un registro en el almacenamiento y retorna el registro con su ID asignado."""
    uid = next_id()
    record["id"] = uid
    _storage[uid] = dict(record)
    return dict(_storage[uid])


def find_all() -> List[Dict[str, Any]]:
    """Retorna todos los registros almacenados como lista."""
    return [dict(v) for v in _storage.values()]


def find_by_id(uid: int) -> Optional[Dict[str, Any]]:
    """Busca un registro por ID. Retorna None si no existe."""
    result = _storage.get(uid)
    return dict(result) if result else None


def update(uid: int, fields: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Actualiza los campos indicados de un registro existente.
    Solo modifica las claves presentes en 'fields', dejando el resto intacto.
    Retorna None si el ID no existe.
    """
    if uid not in _storage:
        return None
    _storage[uid].update(fields)
    return dict(_storage[uid])


def delete(uid: int) -> bool:
    """Elimina un registro por ID. Retorna True si existía, False si no."""
    if uid not in _storage:
        return False
    del _storage[uid]
    return True
