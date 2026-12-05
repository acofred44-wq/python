# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes en una plataforma digital

Autor: Freddy Acosta
"""

# ---------------------------------------------------------------------------
# Constantes de la lógica de negocio (umbrales)
# ---------------------------------------------------------------------------
DURACION_ALTA = 180   # segundos: "Alto" si la duración es mayor a este valor
CLICS_ALTOS = 8       # "Alto" si los clics son mayores a este valor
DURACION_BAJA = 60    # segundos: "Bajo" si la duración es menor a este valor
CLICS_BAJOS = 3       # "Bajo" si los clics son menores a este valor


# ---------------------------------------------------------------------------
# Módulo (función): clasificación del compromiso de una sesión
# ---------------------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Recibe la duración (segundos) y el número de clics de una sesión
    y retorna "Alto", "Medio" o "Bajo"."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


# ---------------------------------------------------------------------------
# Módulo (procedimiento): mostrar el informe
# ---------------------------------------------------------------------------
def mostrar_informe(sesiones):
    """Recorre la matriz de sesiones y muestra el ID del cliente
    con su clasificación final de compromiso."""
    print("=" * 44)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 44)
    print(f"{'ID Cliente':<14}{'Duración (s)':<16}{'Clics':<8}{'Compromiso'}")
    print("-" * 44)
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<14}{duracion:<16}{clics:<8}{nivel}")
    print("=" * 44)


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def main():
    # Matriz: [ID del Cliente, Duración de la sesión (s), Número de clics]
    sesiones = [
        ["C001", 240, 15],   # Alto
        ["C002", 45, 10],    # Bajo (duración < 60)
        ["C003", 120, 5],    # Medio
        ["C004", 300, 2],    # Bajo (clics < 3)
        ["C005", 181, 9],    # Alto (justo por encima de los umbrales)
        ["C006", 180, 8],    # Medio (en el límite, no supera los umbrales)
        ["C007", 90, 3],     # Medio (clics = 3, no es menor a 3)
    ]
    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
