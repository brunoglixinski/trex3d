class Pontuacao:
    def __init__(self, pontos_por_segundo=10.0):
        self.pontos = 0.0
        self.recorde = 0
        self.pontos_por_segundo = pontos_por_segundo

    def reinicia(self):
        # zera a pontuacao mas mantem o recorde
        self.pontos = 0.0

    def atualizar(self, dt):
        # acumula pontos conforme o tempo de sobrevivência (dt em segundos)
        self.pontos += self.pontos_por_segundo * dt

        # atualiza o recorde se a pontuação atual ultrapassar o maior valor
        if int(self.pontos) > self.recorde:
            self.recorde = int(self.pontos)

    @property
    def valor(self):
        # retorna a pontuação inteira para exibir na tela (ex: 00042)
        return int(self.pontos)