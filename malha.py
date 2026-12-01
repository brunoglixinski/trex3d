import math
from vetor import subtrai, escala_vetor, produto_vetorial, normaliza, produto_escalar

def cubo(lado):
    s = lado / 2.0

    vertices = [
        [-s, -s, -s],   # índice 0
        [ s, -s, -s],   # índice 1
        [ s,  s, -s],   # índice 2
        [-s,  s, -s],   # índice 3
        [-s, -s,  s],   # índice 4
        [ s, -s,  s],   # índice 5
        [ s,  s,  s],   # índice 6
        [-s,  s,  s],   # índice 7
    ]

    faces = [
        [4, 5, 6, 7],   # frente
        [1, 0, 3, 2],   # tras
        [5, 1, 2, 6],   # direita
        [0, 4, 7, 3],   # esquerda
        [6, 2, 3, 7],   # cima
        [0, 1, 5, 4],   # baixo
    ]

    return vertices, faces

def normal_face(vertices, face):
    a, b, c = vertices[face[0]], vertices[face[1]], vertices[face[2]]
    ab = subtrai(b, a)
    ac = subtrai(c, a)
    return normaliza(produto_vetorial(ab, ac))

def esfera(raio, n_lon = 8, n_lat = 4):
    vertices = []
    faces = []

    # Polo norte (índice 0)
    vertices.append([0.0, float(raio), 0.0])

    for i in range(1, n_lat):
        phi = math.pi * i / n_lat
        for j in range(0, n_lon):
            theta = 2 * math.pi * j / n_lon
            vertices.append([raio*math.sin(phi)*math.cos(theta), raio*math.cos(phi), raio*math.sin(phi)*math.sin(theta)])

    # Polo sul (último índice)
    vertices.append([0.0, float(-raio), 0.0])

    polo_norte = 0
    polo_sul = len(vertices) - 1

    def idx(i, j):
        return 1 + (i - 1) * n_lon + (j % n_lon)

    # parte norte (triângulos)
    for j in range(n_lon):
        faces.append([polo_norte, idx(1, j + 1), idx(1, j)])

    # faixas intermediárias (quadrados)
    for i in range(1, n_lat - 1):
        for j in range(n_lon):
            faces.append([
                idx(i, j),
                idx(i, j + 1),
                idx(i + 1, j + 1),
                idx(i + 1, j),
            ])

    # parte sul (triângulos)
    for j in range(n_lon):
        faces.append([idx(n_lat - 1, j), idx(n_lat - 1, j + 1), polo_sul])

    return vertices, faces

def plano(xmin, xmax, zmin, zmax):
    vertices = [
        [xmin, 0.0, zmax],  # índice 0
        [xmax, 0.0, zmax],  # índice 1
        [xmax, 0.0, zmin],  # índice 2
        [xmin, 0.0, zmin],  # índice 3
    ]

    faces = [
        [0, 1, 2, 3],   # plano
    ]

    return vertices, faces