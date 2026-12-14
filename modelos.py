"""Modelos inmutables para el análisis académico."""

from typing import NamedTuple, Tuple


class Estudiante(NamedTuple):
    """Representación inmutable de un estudiante y sus notas parciales."""

    codigo: str
    nombre: str
    notas: Tuple[float, ...]


class ResultadoAcademico(NamedTuple):
    """Representación inmutable del resultado final de un estudiante."""

    codigo: str
    nombre: str
    promedio: float
    estado: str
