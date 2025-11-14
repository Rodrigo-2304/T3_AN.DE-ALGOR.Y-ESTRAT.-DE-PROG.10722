from pprint import pprint

laberinto = [
    [1, 1, 1, 1, 99, 1, 1, 1, 0],
    [1, 99, 99, 99, 99, 1, 1, 1, 99],
    [1, 1, 99, 1, 99, 1, 1, 1, 99],
    [99, 1, 99, 1, 99, 99, 1, 1, 99],
    [1, 1, 99, -1, 1, 1, 1, 3, 99],
    [-2, 99, 99, 1, 99, 99, 1, 1, 1],
    [1, 99, 1, -1, 1, 1, 1, 1, 99],
    [1, 99, 99, 99, 99, 2, 1, 1, 99],
    [0, 1, 3, 1, 1, 1, 99, 1, 1]
]

inicio = (0, 8)
fin    = (8, 0)

ENERGIA_INICIAL = 18
N = 9

camino = [[0]*N for _ in range(N)]

solucion_camino = []

movs = [
    (0, -1),
    (1, 0),
    (-1, 0),
    (0, 1)
]

def es_valida(f, c):
    return 0 <= f < N and 0 <= c < N and laberinto[f][c] != 99

def backtrack(f, c, energia, path):

    if (f, c) == fin:
        camino[f][c] = 1
        path.append((f, c))
        solucion_camino[:] = path[:]
        return True

    camino[f][c] = 1
    path.append((f, c))

    for dx, dy in movs:
        nf, nc = f + dx, c + dy

        if not (0 <= nf < N and 0 <= nc < N):
            continue

        if laberinto[nf][nc] == 99:
            continue

        if camino[nf][nc] == 1:
            continue

        valor = laberinto[nf][nc]
        nueva_energia = energia

        if valor > 0:
            nueva_energia -= valor
        elif valor < 0:
            nueva_energia += abs(valor)

        if nueva_energia < 0:
            continue

        if backtrack(nf, nc, nueva_energia, path):
            return True

    path.pop()
    camino[f][c] = 0
    return False

def imprimir_laberinto(mat):
    for fila in mat:
        print(' '.join(f"{x:>3}" for x in fila))

def imprimir_camino_en_matriz():

    display = [['{:>3}'.format(laberinto[r][c]) for c in range(N)] for r in range(N)]
    for r in range(N):
        for c in range(N):
            if (r, c) == inicio:
                display[r][c] = ' I '
            elif (r, c) == fin:
                display[r][c] = ' F '
            elif camino[r][c] == 1:
                display[r][c] = ' P '
            else:
                display[r][c] = f"{laberinto[r][c]:>3}"
    for fila in display:
        print(' '.join(fila))

if __name__ == "__main__":
    print("\nLaberinto original (valores):\n")
    imprimir_laberinto(laberinto)

    print(f"\nInicio: {inicio}  |  Fin: {fin}  |  Energía inicial: {ENERGIA_INICIAL}\n")
    encontrado = backtrack(inicio[0], inicio[1], ENERGIA_INICIAL, [])

    if encontrado:
        print("¡Camino encontrado con la energía disponible!\n")
        print("Matriz del camino (P = camino tomado, I=inicio, F=fin):\n")
        imprimir_camino_en_matriz()
        print("\nSecuencia de pasos (fila, columna) desde inicio hasta fin:\n")
        print(solucion_camino)

        print("\nMatriz binaria del camino (1 = camino):")
        for fila in camino:
            print(fila)
    else:
        print("No existe un camino posible con la energía disponible.\n")
        print("Matriz del intento (1 = celdas que se probaron en los caminos):\n")
        for fila in camino:
            print(fila)