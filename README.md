# Inversión de un presupuesto de publicidad

## Descripción del problema

Una pequeña empresa dispone de un presupuesto de 10 mil dólares para invertir en tres campañas publicitarias. Cada campaña tiene un costo y un retorno estimado. Como las campañas se contratan completas o no se contratan, el problema corresponde a la mochila 0/1. El objetivo es seleccionar la combinación que produzca el mayor retorno sin superar el presupuesto.

## Resultados del programa

El método Greedy ordena las campañas según su densidad de retorno por costo. Por ese criterio elige primero el video en redes, cuya densidad es 5, y obtiene un retorno de 30 mil dólares. Después no puede contratar otra campaña porque solo quedan 4 mil dólares. Esto demuestra que no se cumple la propiedad de elección voraz: elegir la mejor opción local no garantiza una solución global óptima.

## Análisis de Divide y Vencerás

Este problema no se resuelve directamente dividiendo las campañas en dos mitades independientes y resolviendo cada mitad por separado. Las decisiones de una mitad afectan el presupuesto que queda disponible para la otra, por lo que ambas partes están relacionadas. No se cumple la condición de independencia de los subproblemas que requiere el paradigma Divide y Vencerás para combinar soluciones óptimas de manera separada.

## Análisis de Programación Dinámica

En la tabla, el estado `dp[i][w]` representa el retorno máximo que se puede obtener considerando las primeras `i` campañas y un presupuesto disponible de `w`. Los subproblemas se superponen porque se reutilizan resultados de combinaciones anteriores de campañas y presupuestos. Cada casilla compara dos decisiones: excluir la campaña actual o incluirla si su costo cabe en el presupuesto. El resultado máximo es 40 mil dólares, seleccionando email marketing y feria local.

## Análisis de Backtracking

Backtracking probaría las decisiones de contratar o no contratar cada campaña, descartando las combinaciones cuyo costo supere el presupuesto. Con 3 campañas exploraría como máximo `2^3 = 8` subconjuntos; con 30 campañas serían `2^30 = 1.073.741.824` subconjuntos. Su crecimiento exponencial hace que deje de ser práctico cuando aumenta el número de campañas, porque la cantidad de combinaciones crece muy rápidamente.

## Cómo ejecutar el programa

1. Tener instalado Python 3.
2. Abrir PowerShell en la carpeta del proyecto.
3. Ejecutar:

```powershell
py presupuesto.py
```

No se necesitan librerías externas.

## Archivos del repositorio

- `presupuesto.py`: implementación de Greedy y Programación Dinámica.
- `README.md`: explicación del problema, resultados y análisis de los paradigmas.
