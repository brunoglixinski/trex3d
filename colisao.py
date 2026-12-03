def colide_cubo_esfera(cubo_pos, cubo_lado, esf_pos, esf_raio):
    # coordenadas x y z da esfera e cubo
    cubo_x, cubo_y, cubo_z = cubo_pos
    esf_x, esf_y, esf_z = esf_pos

    # calcula a metade do lado do cubo para achar suas paredes
    meio_lado = cubo_lado / 2.0

    # acha o ponto do cubo mais prox do centro da esfera em cada eixo
    # eixo x (esquerda / direita)
    if esf_x < cubo_x - meio_lado:
        ponto_x = cubo_x - meio_lado
    elif esf_x > cubo_x + meio_lado:
        ponto_x = cubo_x + meio_lado
    else:
        ponto_x = esf_x

    # eixo y (baixo / cima)
    if esf_y < cubo_y - meio_lado:
        ponto_y = cubo_y - meio_lado
    elif esf_y > cubo_y + meio_lado:
        ponto_y = cubo_y + meio_lado
    else:
        ponto_y = esf_y

    # eixo z (fundo / frente)
    if esf_z < cubo_z - meio_lado:
        ponto_z = cubo_z - meio_lado
    elif esf_z > cubo_z + meio_lado:
        ponto_z = cubo_z + meio_lado
    else:
        ponto_z = esf_z

    # calcula a distância ao quadrado entre esse ponto mais próximo e o centro da esfera
    dx = esf_x - ponto_x
    dy = esf_y - ponto_y
    dz = esf_z - ponto_z
    distancia_quadrado = (dx ** 2) + (dy ** 2) + (dz ** 2)

    # se a distância for menor que o raio da esfera, houve colisão - true
    # comparando dois val ao quad n é necessario fazer a raiz quad
    return distancia_quadrado < (esf_raio ** 2)