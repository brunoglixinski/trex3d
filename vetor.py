import math

def subtrai(a, b):
    return [a[i] - b[i] for i in range (len(a))]

def escala_vetor(k, a):
    return [k * a[i] for i in range (len(a))]

def produto_escalar(a, b):
    return sum(a[i] * b[i] for i in range(len(a)))

def produto_vetorial(a, b):
    return [a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0]]

def modulo(a):
    return math.sqrt(sum(a[i] ** 2 for i in range(len(a))))

def normaliza(a):
    if modulo(a) == 0:
        raise ValueError("Não pode normalizar o vetor nulo.")
    return [a[i] / modulo(a) for i in range(len(a))]