# ============================================================
# Nombre del estudiante: Jeremy Mateus
# Grupo: 415
# Programa: Ingeniería Multimedia
# Curso: Fundamentos de Programación - 213022 - UNAD
# Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas por un equipo durante la semana
# Código fuente: autoría propia
# ============================================================

# Constantes
LIMITE_HORAS_SEMANALES = 40      # más de 40 horas = sobretiempo
COLUMNAS_ESPERADAS = 6           # nombre + 5 días (lunes a viernes)

# Matriz de datos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
HORAS_EQUIPO = [
    ["Ana",    8, 8, 9, 8, 9],     # 42 horas -> sobretiempo
    ["Luis",   8, 8, 8, 8, 8],     # 40 horas -> justo en el límite
    ["Marta",  6, 7, 8, 7, 6],     # 34 horas
    ["Carlos", 10, 9, 9, 8, 10]    # 46 horas -> sobretiempo
]


def validar_fila(fila):
    """Verifica que la fila tenga el nombre y 5 valores numéricos no negativos.

    Lanza ValueError si los datos no son válidos.
    """
    if not isinstance(fila, list) or len(fila) != COLUMNAS_ESPERADAS:
        raise ValueError(f"Fila inválida {fila}: debe tener {COLUMNAS_ESPERADAS} columnas.")
    for horas in fila[1:]:
        if not isinstance(horas, (int, float)) or horas < 0:
            raise ValueError(f"Horas inválidas en la fila de {fila[0]}: {horas}")


def calcular_total_y_jornada(fila):
    """Calcula las horas semanales de un recurso y clasifica su jornada.

    Recibe una fila [nombre, lunes, martes, miércoles, jueves, viernes].
    Retorna una tupla (total_horas, clasificacion), donde la clasificación es
    "Sobretiempo" si el total supera 40 horas o "Horario estándar" en caso contrario.
    """
    validar_fila(fila)

    total_horas = 0
    for horas_dia in fila[1:]:          # se omite la columna 0 (nombre)
        total_horas += horas_dia

    if total_horas > LIMITE_HORAS_SEMANALES:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el nombre, el total de horas y la jornada de cada recurso."""
    print("=== Informe de horas semanales ===")
    print(f"{'Recurso':<10}{'Total horas':<14}Jornada")
    print("-" * 40)
    for fila in matriz:
        total, jornada = calcular_total_y_jornada(fila)
        print(f"{fila[0]:<10}{total:<14}{jornada}")


def principal():
    """Ejecuta el programa y controla los errores en los datos."""
    try:
        mostrar_informe(HORAS_EQUIPO)
    except ValueError as error:
        print(f"Error en los datos: {error}")


if __name__ == "__main__":
    principal()
