from config import VEL_SALTO, GRAVIDADE, X_CUBO, LADO_CUBO
from stubs_maila import Sol, atualizar_obstaculos, colide_cubo_esfera # trocar pelos arquivos da maila quando possivel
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
        self.obstaculos = []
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
        atualizar_obstaculos(self.obstaculos, dt)
        for ob in self.obstaculos:
            if colide_cubo_esfera((X_CUBO, LADO_CUBO / 2 + self.y, 0), LADO_CUBO, (ob["x"], ob["y"], 0), ob["raio"]):
                self.estado = "fim"
                break
