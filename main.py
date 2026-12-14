"""Punto de entrada del análisis funcional de calificaciones finales."""

from typing import Tuple

from modelos import Estudiante, ResultadoAcademico
from operaciones import (
    ESTRATEGIAS_REPORTE,
    aplicar_transformacion,
    crear_bonificador,
    generar_resumen,
)


def formatear_resultado(res: ResultadoAcademico) -> str:
    """Formatea un ResultadoAcademico a texto sin efectos secundarios."""
    return f"{res.codigo} | {res.nombre:<18} | Promedio: {res.promedio:>5.2f} | {res.estado}"


def main() -> None:
    """Ejecuta el análisis académico manteniendo las estructuras originales intactas."""
    estudiantes_originales: Tuple[Estudiante, ...] = (
        Estudiante("FCI-01", "Ana Torres", (8.5, 9.0, 8.8)),
        Estudiante("FCI-02", "Luis Mendoza", (6.0, 6.5, 7.0)),
        Estudiante("FCI-03", "María López", (9.5, 9.2, 9.8)),
        Estudiante("FCI-04", "Carlos Ruiz", (5.5, 6.0, 5.8)),
        Estudiante("FCI-05", "Sofía Vera", (7.2, 7.5, 7.0)),
    )

    pesos_evaluacion: Tuple[float, ...] = (0.30, 0.30, 0.40)

    resultados, metricas = generar_resumen(
        estudiantes=estudiantes_originales,
        pesos=pesos_evaluacion,
        estrategias=ESTRATEGIAS_REPORTE,
    )

    resultados_con_bono = aplicar_transformacion(resultados, crear_bonificador(0.5))

    print("=== CALIFICACIONES FINALES (FACULTAD DE CIENCIAS INFORMÁTICAS) ===")
    print("\n".join(map(formatear_resultado, resultados)))

    print("\n=== MÉTRICAS DEL GRUPO ===")
    datos = dict(metricas)
    print(f"Promedio general: {datos['promedio_general']}")
    print(f"Total aprobados : {len(datos['aprobados'])}")
    print(f"Total reprobados: {len(datos['reprobados'])}")
    print(f"Mejor estudiante: {formatear_resultado(datos['mejor_estudiante'])}")
    print(f"Peor estudiante : {formatear_resultado(datos['peor_estudiante'])}")

    print("\n=== SIMULACIÓN CON BONIFICACIÓN (+0.5) SIN MUTAR ORIGINALES ===")
    print("\n".join(map(formatear_resultado, resultados_con_bono)))


if __name__ == "__main__":
    main()
