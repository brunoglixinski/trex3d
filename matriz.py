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