# stubs_maila.py -- VERSÕES PROVISÓRIAS das partes da Maila, só para testar o seu lado.
import math
import random
from vetor import subtrai, escala_vetor, produto_escalar, normaliza
from config import (VEL_JOGO, X_SPAWN, X_DESPAWN, DIST_MIN_OBST, DIST_MAX_OBST,
                    RAIO_ESFERA, ALTURA_QUICADA, VEL_SOL, SOL_X_INICIO, SOL_X_FIM,
                    SOL_Y, SOL_Z)

# ---------- iluminacao.py ----------
def cor_face(normal, ponto, pos_luz, dir_observador, material):
    L = normaliza(subtrai(pos_luz, ponto))            # da face até o Sol
    NL = produto_escalar(normal, L)
    difuso = max(0.0, NL)
    especular = 0.0
    if NL > 0:
        R = subtrai(escala_vetor(2 * NL, normal), L)  # reflexão de L em torno de N
        especular = max(0.0, produto_escalar(R, dir_observador)) ** material["brilho"]
    k = material["ka"] + material["kd"] * difuso
    return tuple(min(255, int(c * k + 255 * material["ks"] * especular)) for c in material["cor"])

# ---------- sol.py ----------
class Sol:
    def __init__(self):
        self.x = SOL_X_INICIO
    def atualizar(self, dt):
        self.x -= VEL_SOL * dt
        if self.x < SOL_X_FIM:
            self.x = SOL_X_INICIO
    @property
    def posicao(self):
        return (self.x, SOL_Y, SOL_Z)

# ---------- obstaculos.py ----------
def novo_obstaculo():
    return {"x": X_SPAWN, "y": RAIO_ESFERA, "raio": RAIO_ESFERA, "angulo": 0.0, "t": 0.0}

def atualizar_obstaculos(lista, dt):
    for o in lista:
        o["x"] -= VEL_JOGO * dt
        o["t"] += dt
        o["angulo"] += math.degrees(VEL_JOGO * dt / o["raio"])
        o["y"] = o["raio"] + ALTURA_QUICADA * abs(math.sin(4 * o["t"]))
    lista[:] = [o for o in lista if o["x"] > X_DESPAWN]
    if not lista or lista[-1]["x"] < X_SPAWN - random.uniform(DIST_MIN_OBST, DIST_MAX_OBST):
        lista.append(novo_obstaculo())

# ---------- colisao.py ----------
def colide_cubo_esfera(cubo_pos, cubo_lado, esf_pos, esf_raio):
    meio = cubo_lado / 2
    d2 = 0.0
    for k in range(3):
        mais_perto = max(cubo_pos[k] - meio, min(esf_pos[k], cubo_pos[k] + meio))
        d2 += (esf_pos[k] - mais_perto) ** 2
    return d2 < esf_raio ** 2