from vetor import escala_vetor, produto_escalar

def direcao_observador(n):
    return escala_vetor(-1, n)

def face_visivel(normal, o):
    return True if produto_escalar(normal, o) > 0 else False