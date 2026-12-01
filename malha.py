from vetor import subtrai, escala_vetor, produto_vetorial, normaliza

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
    ab = subtrai(b ,a)
    ac = subtrai(c, a)
    return normaliza(produto_vetorial(ab, ac))