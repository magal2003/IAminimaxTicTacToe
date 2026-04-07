# Reporte del Proyecto: Gato Inteligente (IA)

## Actividad 1: Representación de Estados

Para este proyecto, hemos definido un sistema donde cada configuración del tablero es un **Estado**.

### 1.1 Identificación de Estados
- **Estado Inicial**: Un tablero de 3x3 completamente vacío. En nuestro código, lo representamos como una lista de 9 espacios `[' ', ' ', ..., ' ']`.
- **Estados Intermedios**: Cualquier configuración del tablero con 1 a 8 fichas ('X' u 'O') donde aún no hay un ganador ni se han llenado todos los espacios.
- **Estados Terminales**:
    - **Victoria/Derrota**: Tres fichas del mismo tipo en línea (horizontal, vertical o diagonal).
    - **Empate**: El tablero está lleno y no hay un ganador.

### 1.2 Generación de Sucesores
La función `generar_sucesores` en el código se encarga de:
1. Recibir el estado actual del tablero.
2. Identificar todas las posiciones vacías (`' '`).
3. Para cada posición vacía, crear un **nuevo estado** colocando la ficha del jugador en turno.
4. Cambiar el turno para el siguiente estado.

Este enfoque es fundamental para construir el **Árbol de Búsqueda**, que exploraremos en la Actividad 3.
