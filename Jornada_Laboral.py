"""
Universidad Nacional Abierta y a Distancia UNAD
Escuela de Cieincias Básicas, Tecnología e Ingeniería ECBTI
Curso: Fundamentos de Programación
Tema: Matrices, funciones y clasificación de jornada laboral (Problema 5)
"""

def calcular_y_clasificar_jornada(matriz_horas: list[list]) -> list[dict]:
    """
    Calcula el total de horas semanales por recurso y clasifica su jornada laboral.
    Umbral estándar: hasta 40 horas ('Horario estándar'); mayor a 40 ('Sobretiempo').
    """
    if not isinstance(matriz_horas, list) or len(matriz_horas) == 0:
        raise ValueError("La matriz de horas debe ser una lista no vacía.")

    reporte = []
    for indice, fila in enumerate(matriz_horas, start=1):
        if not isinstance(fila, list) or len(fila) != 6:
            raise ValueError(f"La fila {indice} no cumple con el formato [Nombre, Lun, Mar, Mie, Jue, Vie].")

        nombre = str(fila[0]).strip()
        if not nombre:
            raise ValueError(f"El nombre del recurso en la fila {indice} está vacío.")

        horas_dias = fila[1:]
        for dia_idx, hora in enumerate(horas_dias, start=1):
            if not isinstance(hora, (int, float)) or isinstance(hora, bool):
                raise TypeError(f"Valor no númerico en {nombre} (dia {dia_idx}): {hora!r} .")

            if hora < 0:
                raise ValueError(f"Las horas no pueden ser negativas para {nombre} (dia {dia_idx}): {hora}")

        total_horas = round(sum(horas_dias), 2)
        clasificacion = "Sobretiempo" if total_horas > 40 else "Horario estándar"

        reporte.append({"recurso": nombre, "total_horas": total_horas, "clasificacion": clasificacion})

    return reporte


def mostrar_reporte(reporte: list[dict]) -> None:
    """Imprime el resumen de horas semanales y clasificación por recurso."""
    print("== REPORTE SEMANAL DE JORNADA LABORAL ===")
    for item in reporte:
        print(
            f"Recurso: {item['recurso']:<12} |"
            f"Total horas: {item['total_horas']:>5} | "
            f"Jornada: {item['clasificacion']}"
        )


def main() -> None:
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana", 8, 8, 8, 8, 8],
        ["Luis", 9, 8.5, 8, 9, 8],
        ["Marta", 7, 8, 7.5, 8, 7],
        ["Carlos", 8, 9, 8, 8, 7.5],
    ]

    resultado = calcular_y_clasificar_jornada(matriz_horas)
    mostrar_reporte(resultado)


if __name__ == "__main__":
    main()

            