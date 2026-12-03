from config import VEL_SALTO, GRAVIDADE, X_CUBO, LADO_CUBO
from sol import Sol
from colisao import colide_cubo_esfera
from obstaculos import GerenciadorObstaculos
from pontuacao import Pontuacao

class Jogo:
    def __init__(self):
        self.sol = Sol()
        self.pontuacao = Pontuacao()
        self.reinicia()

    def reinicia(self):
        self.estado = "inicio"
        self.y = 0.0
        self.vy = 0.0
        self.gerenciador = GerenciadorObstaculos()
        self.pontuacao.reinicia()

    def espaco(self):
        if self.estado == "inicio" or self.estado == "fim":
            self.reinicia()
            self.estado = "jogando"
        elif self.estado == "jogando" and self.y == 0.0:
            self.vy = VEL_SALTO

    def atualiza(self, dt):
        self.sol.atualizar(dt)
        if self.estado != "jogando":
            return
        self.pontuacao.atualizar(dt)
        if self.y > 0.0 or self.vy > 0.0:
            self.vy -= GRAVIDADE * dt
            self.y += self.vy * dt
            if self.y <= 0.0:
                self.y = 0.0
                self.vy = 0.0
        self.gerenciador.atualizar(dt)
        for ob in self.gerenciador.obstaculos:
            if colide_cubo_esfera((X_CUBO, LADO_CUBO / 2 + self.y, 0), LADO_CUBO, ob.posicao, ob.raio):
                self.estado = "fim"
                break
