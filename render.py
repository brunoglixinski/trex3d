from matriz import translacao, rotacao_z, escala, multiplica, aplica
from vetor import normaliza, produto_escalar
from malha import normal_face
from visibilidade import face_visivel
from fillpoly import ponto, criaTabAresta, preencheSpans
from stubs_maila import cor_face  # TROCAR por iluminacao quando a Maila entregar

PARTES_CACTO = [
    ((0.0, 1.0, 0.0),   (0.4, 2.0, 0.4)),     # tronco
    ((-0.32, 1.3, 0.0), (0.25, 0.8, 0.25)),   # braço esquerdo
    ((0.32, 0.9, 0.0),  (0.25, 0.8, 0.25)),   # braço direito
]

def matriz_modelo(pos, ang=0.0, esc=1.0):
    return multiplica(translacao(pos[0], pos[1], pos[2]),multiplica(rotacao_z(ang), escala(esc, esc, esc)))

def transforma_malha(vertices, M):
    resultado = []
    for i in vertices:
        resultado.append(list(aplica(M, i)))

    return resultado

def desenha_objeto(tela, malha, M_modelo, T, o, material, pos_luz, iluminado = True):
    vertices, faces = malha
    vw = transforma_malha(vertices, M_modelo)
    for f in faces:
        n = normal_face(vw, f)
        if not face_visivel(n, o):
            continue
        centro = [sum(vw[i][k] for i in f) / len(f) for k in range(3)]

        pts = []
        for i in f:
            xs, ys, zs = aplica(T, vw[i])
            pts.append(ponto(round(xs), round(ys)))
        cor = cor_face(n, centro, pos_luz, o, material) if iluminado else material["cor"]
        ta = criaTabAresta(pts)
        if not ta:
            continue
        for y, x1, x2 in preencheSpans(ta):
            tela.fill(cor, (x1, y, x2 - x1, 1))

def desenha_cacto(tela, malha_caixa, pos, esc, T, o, material, pos_luz):
    M_base = matriz_modelo(pos, 0.0, esc)

    for desloc, dims in PARTES_CACTO:
        M_parte = multiplica(translacao(desloc[0], desloc[1], desloc[2]), escala(dims[0], dims[1], dims[2]))
        m = multiplica(M_base, M_parte)
        desenha_objeto(tela, malha_caixa, m, T, o, material, pos_luz)