# Proyecto: Inversión de un presupuesto de publicidad
# Algoritmos y Estructuras de Datos - Unidad 5

def mejor_inversion(campanas, presupuesto):
    """
    Resuelve el problema de la mochila 0/1 mediante programación dinámica.

    Devuelve:
        - retorno_maximo: mayor retorno posible sin superar el presupuesto.
        - seleccionadas: nombres de las campañas que producen ese retorno.
    """
    n = len(campanas)

    # dp[i][w] representa el retorno máximo usando las primeras i campañas
    # con un presupuesto disponible de w.
    dp = [[0 for _ in range(presupuesto + 1)] for _ in range(n + 1)]

    # Construcción de la tabla de programación dinámica.
    for i in range(1, n + 1):
        nombre, costo, retorno = campanas[i - 1]

        for w in range(presupuesto + 1):
            # Opción 1: no contratar la campaña actual.
            dp[i][w] = dp[i - 1][w]

            # Opción 2: contratarla, si alcanza el presupuesto.
            if costo <= w:
                valor_con_campana = retorno + dp[i - 1][w - costo]
                dp[i][w] = max(dp[i][w], valor_con_campana)

    # Reconstrucción: recorrer la tabla desde la última casilla hacia atrás.
    seleccionadas = []
    w = presupuesto

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            nombre, costo, retorno = campanas[i - 1]
            seleccionadas.append(nombre)
            w -= costo

    seleccionadas.reverse()
    retorno_maximo = dp[n][presupuesto]

    return retorno_maximo, seleccionadas


def inversion_greedy(campanas, presupuesto):
    """
    Aplica una estrategia voraz: ordena por retorno/costo y contrata
    cada campaña mientras el presupuesto disponible lo permita.
    """
    ordenadas = sorted(campanas, key=lambda c: c[2] / c[1], reverse=True)

    retorno_total = 0
    seleccionadas = []
    disponible = presupuesto

    for nombre, costo, retorno in ordenadas:
        if costo <= disponible:
            seleccionadas.append(nombre)
            disponible -= costo
            retorno_total += retorno

    return retorno_total, seleccionadas


if __name__ == "__main__":
    campanas = [
        ("video en redes", 6, 30),
        ("email marketing", 5, 20),
        ("feria local", 5, 20),
    ]

    presupuesto = 10

    retorno_greedy, seleccion_greedy = inversion_greedy(campanas, presupuesto)
    retorno_dp, seleccion_dp = mejor_inversion(campanas, presupuesto)

    print("=" * 60)
    print("COMPARACIÓN DE MÉTODOS: INVERSIÓN EN PUBLICIDAD")
    print("=" * 60)
    print(f"Presupuesto disponible: ${presupuesto} mil dólares\n")

    print("MÉTODO GREEDY")
    print(f"Campañas elegidas: {', '.join(seleccion_greedy)}")
    print(f"Retorno total: ${retorno_greedy} mil dólares\n")

    print("PROGRAMACIÓN DINÁMICA")
    print(f"Campañas elegidas: {', '.join(seleccion_dp)}")
    print(f"Retorno total: ${retorno_dp} mil dólares\n")

    print("RESULTADO DE LA COMPARACIÓN")
    print(f"Ganancia adicional con programación dinámica: "
          f"${retorno_dp - retorno_greedy} mil dólares")
    print("=" * 60)
