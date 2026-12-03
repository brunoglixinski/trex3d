import pygame
import math
from config import LARGURA, ALTURA, FPS, COR_CEU, CAM_ELEVACAO_GRAUS, CAM_GIRO_GRAUS, CAM_VRP, JANELA_LARGURA, CAM_VUP, CHAO_X_MIN, CHAO_X_MAX, CHAO_Z_MIN, CHAO_Z_MAX, LADO_CUBO, X_CUBO, RAIO_ESFERA, RAIO_SOL
from fillpoly import ponto, criaTabAresta, preencheSpans
from vetor import subtrai
from pipeline import matriz_pipeline, base_ocular
from visibilidade import direcao_observador
from malha import plano, cubo, esfera
from render import matriz_modelo, desenha_objeto, desenha_cacto
from jogo import Jogo

pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("T-Rex 3D")
relogio = pygame.time.Clock()

rodando = True

e = math.radians(CAM_ELEVACAO_GRAUS)
g = math.radians(CAM_GIRO_GRAUS)
d = [math.sin(g)*math.cos(e), math.sin(e), math.cos(g)*math.cos(e)]
vrp = list(CAM_VRP)
p = subtrai(vrp, d)
su = JANELA_LARGURA / 2
sv = su * ALTURA / LARGURA
T = matriz_pipeline(vrp, p, list(CAM_VUP), su, sv, -30, 30, 0, LARGURA - 1, 0, ALTURA - 1)
u, v, n = base_ocular(vrp, p, list(CAM_VUP))
o = direcao_observador(n)

malha_chao = plano(CHAO_X_MIN, CHAO_X_MAX, CHAO_Z_MIN, CHAO_Z_MAX)
malha_cubo = cubo(LADO_CUBO)
M_chao = matriz_modelo((0, 0, 0))
# M_cubo = matriz_modelo((X_CUBO, LADO_CUBO / 2, 0))
malha_esfera = esfera(RAIO_ESFERA)
malha_sol = esfera(RAIO_SOL)

MAT_CUBO   = {"cor": (120, 120, 120), "ka": 0.25, "kd": 0.75, "ks": 0.4,  "brilho": 20}
MAT_CHAO   = {"cor": (222, 184, 135), "ka": 0.30, "kd": 0.70, "ks": 0.05, "brilho": 5}
MAT_ESFERA = {"cor": (40, 140, 40),   "ka": 0.25, "kd": 0.75, "ks": 0.6,  "brilho": 30}
MAT_SOL    = {"cor": (255, 220, 0)}
MAT_CACTO = {"cor": (30, 110, 50), "ka": 0.25, "kd": 0.75, "ks": 0.1, "brilho": 10}
CACTOS = [((-9.0, 0.0, -2.0), 0.8), ((-3.0, 0.0, -2.5), 1.3),
          ((4.0, 0.0, -2.0), 1.0), ((8.5, 0.0, -2.5), 1.6)]

jogo = Jogo()

fonte = pygame.font.SysFont(None, 28)

while rodando:
    dt = relogio.tick(FPS) / 1000.0     # segundos desde o quadro anterior

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            jogo.espaco()

    jogo.atualiza(dt)

    pos_luz = jogo.sol.posicao

    tela.fill(COR_CEU)

    pygame.display.set_caption("T-Rex 3D - " + jogo.estado)

    M_cubo = matriz_modelo((X_CUBO, LADO_CUBO / 2 + jogo.y, 0))
    M_sol = matriz_modelo(jogo.sol.posicao)

    desenha_objeto(tela, malha_sol, M_sol, T, o, MAT_SOL, pos_luz, iluminado = False)
    desenha_objeto(tela, malha_chao, M_chao, T, o, MAT_CHAO, pos_luz)
    for pos, esc in CACTOS:
        desenha_cacto(tela, malha_cubo, pos, esc, T, o, MAT_CACTO, pos_luz)
    for ob in jogo.gerenciador.obstaculos:
        M_ob = matriz_modelo(ob.posicao, ob.rot_z)
        desenha_objeto(tela, malha_esfera, M_ob, T, o, MAT_ESFERA, pos_luz)
    desenha_objeto(tela, malha_cubo, M_cubo, T, o, MAT_CUBO, pos_luz)

    tela.blit(fonte.render(f"HI {jogo.pontuacao.recorde:05d}  {jogo.pontuacao.valor:05d}", True, (60, 60, 60)), (LARGURA - 200, 10))

    pygame.display.flip()

pygame.quit()