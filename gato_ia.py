"""
PROYECTO: Sistema Inteligente para el Juego del Gato
ACTIVIDAD 1: Representación y Desarrollo de Estados
Apuntes y comentarios de Código por Iván Almaraz con fines pedagógicos para la consulta y análisis del proyecto.

En IA, la representación es fundamental. Aquí definimos el tablero
como una lista de 9 posiciones, facilitando la manipulación de estados.

Dentro de mi código implemento explicaciones propias de la ingeniería detrás del funcionamiento del programa con fines de consulta y análisis. 
"""

class JuegoGato:

    #Se define el constructor
    def __init__(self, tablero=None, turno='X'):
        self.tablero = tablero if tablero else [' ' for _ in range(9)] #Generación de lista plana representante del tablero, 9 posiciones.
        self.turno = turno

    def mostrar_tablero(self):#Función que muestra el tablero separado por parentesis de 3 en 3.      
        for i in range(0, 9, 3): 
            print(f" {self.tablero[i]} | {self.tablero[i+1]} | {self.tablero[i+2]} ")
            if i < 6:
                print("-----------")

    def verificar_ganador(self):
        lineas_victoria = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)            
        ]

        for a,b,c in lineas_victoria: # Aquí 'a', 'b' y 'c' toman los valores de cada tupla (ej. 0, 1, 2)
            if self.tablero[a] == self.tablero[b] == self.tablero[c] != ' ':
                return self.tablero[a]
        
        return None


    def es_empate(self):
        return ' ' not in self.tablero and self.verificar_ganador() is None

   
    def generar_sucesores(self):  #Función que genera los estados sucesores a partir de acciones válidas.
        sucesores = []
        proximo_turno = 'O' if self.turno == 'X' else 'X'   #Se define el turno del proximo jugador
        
        for i in range(9):
            if self.tablero[i] == ' ':
                nuevo_tablero = list(self.tablero) #Se crea una copia del tablero una vez encontrado el espacio vacío.
                nuevo_tablero[i] = self.turno
                sucesores.append(JuegoGato(nuevo_tablero, proximo_turno)) #Cada jugada posible se convierte en un nuevo objeto JuegoGato, árbol de busqueda en IA
        
        return sucesores


    def mejor_movimiento_ia(self, jugador_ai='O'):
        """
        Función que actúa como puente inicial para el algoritmo Minimax. Simula cada uno
        de los primeros movimientos posibles y utiliza Minimax para proyectar los resultados
        al final de cada rama, seleccionando finalmente la jugada con el mejor desenlace.
        """
        mejor_puntaje = -float('inf')
        mejor_movimiento = None
        
        # Iteramos sobre los índices del tablero directamente (0 a 8) para evaluar casillas vacías.
        for i in range(9):
            if self.tablero[i] == ' ':
                # Transición de estado: Simulamos la jugada creando una copia del tablero actual.
                nuevo_tablero = list(self.tablero)
                nuevo_tablero[i] = jugador_ai
                proximo_turno = 'O' if jugador_ai == 'X' else 'X'
                
                # Creamos el Nodo sucesor con este movimiento aplicado.
                sucesor = JuegoGato(nuevo_tablero, proximo_turno)
                
                # Ya que la IA acaba de simular su turno inicial, el primer paso en el árbol Minimax 
                # debe medir la respuesta del humano (evaluando is_maximizing = False).
                puntaje = sucesor.minimax(False, jugador_ai)
                
                # Si es un mejor resultado garantizado en base a la evaluación del árbol, lo actualizamos.
                if puntaje > mejor_puntaje:
                    mejor_puntaje = puntaje
                    mejor_movimiento = i
                    
        return mejor_movimiento 

    
    def minimax(self, is_maximizing, jugador_ai='O'):
        """
        Algoritmo Minimax: Evalúa recursivamente todos los estados posibles (ramas del árbol de juego)
        para encontrar la jugada matemáticamente óptima. 
        - is_maximizing: Booleano que indica si es el turno de la IA (busca maximizar su puntuación) 
                         o del Humano (busca minimizar la puntuación de la IA).
        - jugador_ai: Define qué símbolo representa a la inteligencia artificial.
        """
        # 1. Caso base (Evaluación de Nodos Hoja): Verificar si el estado actual es terminal.
        ganador = self.verificar_ganador()
        if ganador == jugador_ai:
            return 1  # La IA gana en este estado, otorgamos un valor positivo (Recompensa).
        elif ganador is not None:
            return -1 # El humano gana en este estado, otorgamos un valor negativo (Castigo).
        elif self.es_empate():
            return 0  # El juego termina en empate, valor neutral.

        # 2. Fase de maximización (Turno de la IA)
        if is_maximizing:
            mejor_puntaje = -float('inf') # Inicializamos con el peor caso (infinito negativo).
            for sucesor in self.generar_sucesores():
                # Llamada recursiva profundizando en el árbol. El siguiente nivel será minimizador.
                puntaje = sucesor.minimax(False, jugador_ai)
                # La IA siempre elige la rama que le devuelva la mayor ganancia.
                mejor_puntaje = max(mejor_puntaje, puntaje)
            return mejor_puntaje
        
        # 3. Fase de minimización (Turno del humano opositor)
        else:
            mejor_puntaje = float('inf') # Inicializamos con el peor caso para el oponente (infinito positivo).
            for sucesor in self.generar_sucesores():
                # Llamada recursiva. Asumimos el comportamiento óptimo del oponente, por lo que buscará minimizar el puntaje de la IA.
                puntaje = sucesor.minimax(True, jugador_ai)
                mejor_puntaje = min(mejor_puntaje, puntaje)
            return mejor_puntaje


def jugar_contra_ia():
    """
    Controlador principal del agente inteligente. Orquesta la interacción entre 
    el Humano (Usuario) y la Inteligencia Artificial (Agente Reactivo con Estado y Minimax). 
    Mantiene el bucle de juego hasta observar una condición terminal.
    """
    print("=== BIENVENIDO AL JUEGO DEL GATO CONTRA LA IA (MINIMAX) ===")
    print("Cada casilla del tablero está representada por un número (0 al 8) de la siguiente manera:")
    print(" 0 | 1 | 2 \n-----------\n 3 | 4 | 5 \n-----------\n 6 | 7 | 8 ")
    print("========================================================\n")
    
    # Instanciamos el ambiente en su estado inicial.
    juego = JuegoGato() 
    humano = 'X'
    ia = 'O'
    
    while True:
        juego.mostrar_tablero()
        print(f"\n--- Turno de '{juego.turno}' ---")
        
        # Bloque de acción del Jugador Humano
        if juego.turno == humano:
            movimiento = -1
            # Bucle de validación para asegurar que se ingresa una casilla válida y vacía.
            while movimiento not in range(9) or juego.tablero[movimiento] != ' ':
                try:
                    movimiento = int(input(f"Ingresa la posici\u00f3n de tu jugada (0-8): "))
                    if movimiento not in range(9):
                        print("Por favor ingresa un número entre 0 y 8.")
                    elif juego.tablero[movimiento] != ' ':
                        print("Esa casilla ya está ocupada. Por favor intenta con otra.")
                except ValueError:
                    print("Entrada inválida. Ingresa un número entero entre 0 y 8.")
            
            # Aplicamos la acción cambiando el estado del tablero
            juego.tablero[movimiento] = humano
            juego.turno = ia # Se transfiere el turno al siguiente jugador.
            
        # Bloque de acción de la IA Autónoma
        else:
            print("El agente (IA) está procesando el árbol Minimax y buscando su mejor movimiento...")
            mejor_movimiento = juego.mejor_movimiento_ia(ia)
            juego.tablero[mejor_movimiento] = ia
            print(f"La IA eligió jugar en la casilla {mejor_movimiento}.")
            juego.turno = humano # Transferencia de turno back al jugador.
        
        print("\n===============================")
            
        # Monitoreo de finalización de juego (Estados terminales)
        ganador = juego.verificar_ganador()
        if ganador is not None:
            juego.mostrar_tablero()
            if ganador == humano:
                print("¡Felicidades, has doblegado al algoritmo! Ganaste.")
            else:
                print("¡La IA (Minimax) gana esta partida! Suerte para la próxima.")
            break
        elif juego.es_empate():
            juego.mostrar_tablero()
            print("¡Es un empate! Se alcanzó un equilibrio.")
            break

# Inicia la ejecución si este script se corre de forma directa.
if __name__ == "__main__":
    jugar_contra_ia()
    
    


