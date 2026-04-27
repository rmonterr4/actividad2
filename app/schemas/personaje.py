# app/schemas/personaje.py
"""
Esquemas Pydantic para validación de entrada y salida de datos de personajes.

PersonajeEntrada: valida los datos enviados por el cliente al crear o actualizar.
PersonajeSalida:  representa la estructura completa del personaje almacenado.
PersonajeActualizacion: todos los campos opcionales para actualizaciones parciales (PATCH).
"""

from pydantic import BaseModel, Field
from typing import Optional


class PersonajeEntrada(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=60, description="Nombre del personaje")
    color_piel: str = Field(..., min_length=2, max_length=40, description="Color de piel del personaje")
    raza: str = Field(..., min_length=2, max_length=40, description="Raza del personaje")
    fuerza: int = Field(default=10, ge=1, le=100, description="Estadística de fuerza (1-100)")
    agilidad: int = Field(default=10, ge=1, le=100, description="Estadística de agilidad (1-100)")
    magia: int = Field(default=10, ge=1, le=100, description="Estadística de magia (1-100)")
    conocimiento: int = Field(default=10, ge=1, le=100, description="Estadística de conocimiento (1-100)")


class PersonajeSalida(BaseModel):
    id: int
    nombre: str
    color_piel: str
    raza: str
    fuerza: int
    agilidad: int
    magia: int
    conocimiento: int


class PersonajeActualizacion(BaseModel):
    """Todos los campos son opcionales para permitir actualizaciones parciales."""
    nombre: Optional[str] = Field(default=None, min_length=2, max_length=60)
    color_piel: Optional[str] = Field(default=None, min_length=2, max_length=40)
    raza: Optional[str] = Field(default=None, min_length=2, max_length=40)
    fuerza: Optional[int] = Field(default=None, ge=1, le=100)
    agilidad: Optional[int] = Field(default=None, ge=1, le=100)
    magia: Optional[int] = Field(default=None, ge=1, le=100)
    conocimiento: Optional[int] = Field(default=None, ge=1, le=100)
