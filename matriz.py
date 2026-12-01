import math

def identidade():
    return [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]

def aplica(M, ponto):
    x, y, z = ponto
    vetor = [x, y, z, 1]
    resultado = []
    for i in range(4):
        soma = 0
        for j in range(4):
            soma += M[i][j] * vetor[j]
        resultado.append(soma)

    return resultado[0], resultado[1], resultado[2]

def multiplica(A, B):
    C = []
    for i in range(4):
        linha = []
        for j in range(4):
            soma = 0
            for k in range(4):
                soma += A[i][k] * B[k][j]
            linha.append(soma)
        C.append(linha)

    return C

def translacao(tx, ty, tz):
    M = identidade()
    M[0][3] = tx
    M[1][3] = ty
    M[2][3] = tz
    return M

def escala(sx, sy, sz):
    M = identidade()
    M[0][0] = sx
    M[1][1] = sy
    M[2][2] = sz
    return M

def rotacao_z(ang):
    M = identidade()
    rad = math.radians(ang)
    M[0][0] = math.cos(rad)
    M[0][1] = -math.sin(rad)
    M[1][0] = math.sin(rad)
    M[1][1] = math.cos(rad)
    return M

def rotacao_y(ang):
    M = identidade()
    rad = math.radians(ang)
    M[0][0] = math.cos(rad)
    M[0][2] = math.sin(rad)
    M[2][0] = -math.sin(rad)
    M[2][2] = math.cos(rad)
    return M

def rotacao_x(ang):
    M = identidade()
    rad = math.radians(ang)
    M[1][1] = math.cos(rad)
    M[1][2] = -math.sin(rad)
    M[2][1] = math.sin(rad)
    M[2][2] = math.cos(rad)
    return M