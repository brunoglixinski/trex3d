from config import VEL_SALTO, GRAVIDADE

class Jogo:
    def __init__(self):
        self.reinicia()

    def reinicia(self):
        self.estado = "inicio"
        self.y = 0.0
        self.vy = 0.0

    def espaco(self):
        if self.estado == "inicio" or self.estado == "fim":
            self.reinicia()
            self.estado = "jogando"
        elif self.estado == "jogando" and self.y == 0.0:
            self.vy = VEL_SALTO

    def atualiza(self, dt):
        if self.estado != "jogando":
            return
        if self.y > 0.0 or self.vy > 0.0:
            self.vy -= GRAVIDADE * dt
            self.y += self.vy * dt
            if self.y <= 0.0:
                self.y = 0.0
                self.vy = 0.0