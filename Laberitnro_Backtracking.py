laberinto = [
    ['F',  1,  1,  1,  0,  1,  1,  1,  1],
    [-2,   0,  0, -1,  0,  1,  0,  1,  0],
    [ 1,   1,  0,  1,  1,  1,  0,  1,  0],
    [ 0,   1,  0, -1,  0,  0,  0, -1,  0],
    [ 1,   1,  1,  1,  1,  1,  1,  1,  0],
    [-1,   0,  0,  0,  0,  0,  0,  1,  1],
    [ 1,   1,  1,  1, -1,  1,  1,  1,  0],
    [ 1,   0,  0,  1,  0,  1,  0,  1,  0],
    ['I',  1, -1,  1,  1,  1,  0,  1,  1],
]

FILAS = len(laberinto)
COLUMNAS = len(laberinto[0])

INICIO = (8, 0)
LLEGADA = (0, 0)

VIDAS_INICIALES = 3

MOVIMIENTOS = [
    (1,  0,  "ABAJO"),
    (0,  1,  "DERECHA"),
    (-1, 0,  "ARRIBA"),
    (0, -1,  "IZQUIERDA"),
]

VERDE = "\033[92m"
RESET = "\033[0m"

visitado = [[False] * COLUMNAS for _ in range(FILAS)]
camino_solucion = []
contador_pasos = 0
total_avances = 0
total_retrocesos = 0


def valor_celda(f, c):
    v = laberinto[f][c]
    if v in ('I', 'F'):
        return 1
    return v


def dentro_de_rango(f, c):
    return 0 <= f < FILAS and 0 <= c < COLUMNAS


def imprimir_matriz(matriz, titulo="Laberinto", camino_actual=None):
    camino_actual = set(camino_actual) if camino_actual else set()
    print(f"\n{titulo}")
    ancho = COLUMNAS * 6
    print("-" * ancho)
    for f in range(FILAS):
        fila_texto = ""
        for c in range(COLUMNAS):
            texto = f"{str(matriz[f][c]):>6}"
            if (f, c) in camino_actual:
                texto = f"{VERDE}{texto}{RESET}"
            fila_texto += texto
        print(fila_texto)
    print("-" * ancho)


def backtracking(f, c, vidas, camino, nivel=0):
    global contador_pasos, total_avances, total_retrocesos
    sangria = "    " * nivel

    contador_pasos += 1
    total_avances += 1
    camino.append((f, c))
    visitado[f][c] = True

    print(f"\nPaso {contador_pasos:>3} {sangria}>> AVANZA a ({f},{c}) "
          f"[celda={laberinto[f][c]}] | vidas restantes: {vidas}")
    imprimir_matriz(laberinto, "Camino recorrido hasta este paso", camino)

    if (f, c) == LLEGADA:
        print(f"\n*** META ALCANZADA en ({f},{c}) con {vidas} vida(s) restante(s) ***")
        return True

    for df, dc, nombre in MOVIMIENTOS:
        nf, nc = f + df, c + dc

        if not dentro_de_rango(nf, nc):
            continue
        if visitado[nf][nc]:
            continue

        valor = valor_celda(nf, nc)
        if valor == 0:
            continue

        costo_vidas = abs(valor) if valor < 0 else 0
        vidas_nuevas = vidas - costo_vidas

        if vidas_nuevas < 1:
            print(f"         {sangria}   x {nombre} a ({nf},{nc}) descartado "
                  f"(perderia sus 3 vidas)")
            continue

        print(f"         {sangria}-> intenta {nombre} hacia ({nf},{nc})")
        if backtracking(nf, nc, vidas_nuevas, camino, nivel + 1):
            return True

    contador_pasos += 1
    total_retrocesos += 1
    print(f"Paso {contador_pasos:>3} {sangria}<< RETROCEDE desde ({f},{c}) "
          f"(sin movimientos validos) | vidas en este punto: {vidas}")

    camino.pop()
    visitado[f][c] = False
    return False


def construir_matriz_resultado(camino):
    resultado = [[laberinto[f][c] for c in range(COLUMNAS)] for f in range(FILAS)]
    for i, (f, c) in enumerate(camino):
        if (f, c) not in (INICIO, LLEGADA):
            resultado[f][c] = f"({i})"
    return resultado


def main():
    imprimir_matriz(laberinto, "LABERINTO ORIGINAL (9 x 9)")

    print("\nIniciando busqueda con backtracking...")
    print(f"Salida  (I): {INICIO}")
    print(f"Llegada (F): {LLEGADA}")
    print(f"Vidas iniciales: {VIDAS_INICIALES}")
    print("Orden de movimientos: ABAJO, DERECHA, ARRIBA, IZQUIERDA")

    encontrado = backtracking(INICIO[0], INICIO[1], VIDAS_INICIALES, camino_solucion)

    print("\n" + "=" * 60)
    print(f"Resumen del proceso: {total_avances} avance(s) y "
          f"{total_retrocesos} retroceso(s) | total de pasos: {contador_pasos}")
    if encontrado:
        print("RESULTADO: el raton SI logro salir del laberinto.")
        print(f"Pasos en el camino final: {len(camino_solucion)}")
        print("Camino seguido (fila,columna):")
        print(" -> ".join(str(p) for p in camino_solucion))
        matriz_resultado = construir_matriz_resultado(camino_solucion)
        imprimir_matriz(matriz_resultado, "MATRIZ CON EL CAMINO DE SALIDA", camino_solucion)
    else:
        print("RESULTADO: el raton NO logro salir del laberinto")
        print("(se quedaria sin sus 3 vidas en todos los caminos posibles).")
        imprimir_matriz(laberinto, "LABERINTO ORIGINAL (no se encontro solucion)")
    print("=" * 60)


if __name__ == "__main__":
    main()
