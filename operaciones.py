"""Funciones puras, de primera clase y de orden superior (sin for ni while)."""

from functools import reduce
from typing import Callable, Mapping, Tuple

from modelos import Estudiante, ResultadoAcademico


def calcular_promedio_ponderado(
    notas: Tuple[float, ...],
    pesos: Tuple[float, ...],
) -> float:
    """Calcula el promedio ponderado usando zip, map y reduce."""
    if not notas or len(notas) != len(pesos):
        raise ValueError("Las notas y los pesos deben tener la misma longitud y no estar vacíos.")

    productos = map(lambda par: par[0] * par[1], zip(notas, pesos))
    total = reduce(lambda acc, val: acc + val, productos, 0.0)
    return round(total, 2)


def clasificar_estado(promedio: float, nota_minima: float = 7.0) -> str:
    """Determina de forma pura si un promedio es Aprobado o Reprobado."""
    return "Aprobado" if promedio >= nota_minima else "Reprobado"


def crear_evaluador(
    pesos: Tuple[float, ...],
    nota_minima: float = 7.0,
) -> Callable[[Estudiante], ResultadoAcademico]:
    """Fábrica de funciones: retorna una función pura que evalúa a un estudiante."""

    def evaluar(est: Estudiante) -> ResultadoAcademico:
        promedio = calcular_promedio_ponderado(est.notas, pesos)
        return ResultadoAcademico(
            codigo=est.codigo,
            nombre=est.nombre,
            promedio=promedio,
            estado=clasificar_estado(promedio, nota_minima),
        )

    return evaluar


def crear_filtro_estado(estado_objetivo: str) -> Callable[[ResultadoAcademico], bool]:
    """Retorna un predicado puro para filtrar resultados según su estado."""
    return lambda res: res.estado == estado_objetivo


def crear_bonificador(
    puntos_extra: float,
    nota_maxima: float = 10.0,
) -> Callable[[ResultadoAcademico], ResultadoAcademico]:
    """Retorna una función pura que genera un nuevo ResultadoAcademico con bonificación."""
    return lambda res: ResultadoAcademico(
        codigo=res.codigo,
        nombre=res.nombre,
        promedio=min(nota_maxima, round(res.promedio + puntos_extra, 2)),
        estado=clasificar_estado(min(nota_maxima, round(res.promedio + puntos_extra, 2))),
    )


def aplicar_transformacion(
    resultados: Tuple[ResultadoAcademico, ...],
    transformador: Callable[[ResultadoAcademico], ResultadoAcademico],
) -> Tuple[ResultadoAcademico, ...]:
    """Aplica un transformador usando map sin mutar la tupla original."""
    return tuple(map(transformador, resultados))


def filtrar_resultados(
    resultados: Tuple[ResultadoAcademico, ...],
    predicado: Callable[[ResultadoAcademico], bool],
) -> Tuple[ResultadoAcademico, ...]:
    """Filtra resultados usando filter sin mutar la tupla original."""
    return tuple(filter(predicado, resultados))


def calcular_promedio_general(resultados: Tuple[ResultadoAcademico, ...]) -> float:
    """Calcula el promedio general del grupo usando reduce."""
    if not resultados:
        return 0.0
    suma = reduce(lambda acc, res: acc + res.promedio, resultados, 0.0)
    return round(suma / len(resultados), 2)


def obtener_extremo(
    resultados: Tuple[ResultadoAcademico, ...],
    comparador: Callable[[ResultadoAcademico, ResultadoAcademico], ResultadoAcademico],
) -> ResultadoAcademico:
    """Obtiene el mayor o menor promedio usando reduce y un comparador."""
    if not resultados:
        raise ValueError("La colección de resultados no puede estar vacía.")
    return reduce(comparador, resultados)


comparar_mayor: Callable[[ResultadoAcademico, ResultadoAcademico], ResultadoAcademico] = (
    lambda a, b: a if a.promedio >= b.promedio else b
)

comparar_menor: Callable[[ResultadoAcademico, ResultadoAcademico], ResultadoAcademico] = (
    lambda a, b: a if a.promedio <= b.promedio else b
)

ESTRATEGIAS_REPORTE: Mapping[str, Callable[[Tuple[ResultadoAcademico, ...]], object]] = {
    "promedio_general": calcular_promedio_general,
    "aprobados": lambda rs: filtrar_resultados(rs, crear_filtro_estado("Aprobado")),
    "reprobados": lambda rs: filtrar_resultados(rs, crear_filtro_estado("Reprobado")),
    "mejor_estudiante": lambda rs: obtener_extremo(rs, comparar_mayor),
    "peor_estudiante": lambda rs: obtener_extremo(rs, comparar_menor),
}


def generar_resumen(
    estudiantes: Tuple[Estudiante, ...],
    pesos: Tuple[float, ...],
    estrategias: Mapping[str, Callable[[Tuple[ResultadoAcademico, ...]], object]],
) -> Tuple[Tuple[ResultadoAcademico, ...], Tuple[Tuple[str, object], ...]]:
    """Orquesta el análisis declarativo retornando resultados y métricas inmutables."""
    evaluar = crear_evaluador(pesos=pesos, nota_minima=7.0)
    resultados = tuple(map(evaluar, estudiantes))

    metricas = tuple(
        map(
            lambda item: (item[0], item[1](resultados)),
            estrategias.items(),
        )
    )
    return resultados, metricas
