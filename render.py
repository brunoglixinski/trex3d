from matriz import translacao, rotacao_z, escala, multiplica, aplica
from vetor import normaliza, produto_escalar
from malha import normal_face
from visibilidade import face_visivel
from fillpoly import ponto, criaTabAresta, preencheSpans

def matriz_modelo(pos, ang=0.0, esc=1.0):
    return multiplica(translacao(pos[0], pos[1], pos[2]),multiplica(rotacao_z(ang), escala(esc, esc, esc)))

def transforma_malha(vertices, M):
    resultado = []
    for i in vertices:
        resultado.append(list(aplica(M, i)))

    return resultado

def cor_provisoria(normal, cor_base):
    luz = normaliza([0.3, 0.8, 0.5])                         # luz fixa, só para teste
    k = 0.3 + 0.7 * max(0.0, produto_escalar(normal, luz))   # ambiente + difuso
    return tuple(min(255, int(c * k)) for c in cor_base)

def desenha_objeto(tela, malha, M_modelo, T, o, cor_base, iluminado = True):
    vertices, faces = malha
    vw = transforma_malha(vertices, M_modelo)
    for f in faces:
        n = normal_face(vw, f)
        if not face_visivel(n, o):
            continue

        pts = []
        for i in f:
            xs, ys, zs = aplica(T, vw[i])
            pts.append(ponto(round(xs), round(ys)))
        cor = cor_provisoria(n, cor_base) if iluminado else cor_base
        ta = criaTabAresta(pts)
        if not ta:
            continue
        for y, x1, x2 in preencheSpans(ta):
            tela.fill(cor, (x1, y, x2 - x1, 1))