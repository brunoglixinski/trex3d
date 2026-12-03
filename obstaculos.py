import random
from config import (
    CHAO_Y,
    VEL_JOGO,
    OBSTACULO_RAIO,
    OBSTACULO_X_INICIO,
    OBSTACULO_X_FIM,
    OBSTACULO_VEL_ROTACAO,
    OBSTACULO_AMPLITUDE_QUICO,
    OBSTACULO_FREQ_QUICO,
    OBSTACULO_INTERVALO_MIN,
    OBSTACULO_INTERVALO_MAX,
)
import math


class Obstaculo:
    def __init__(self, x=OBSTACULO_X_INICIO):
        self.x = x
        self.raio = OBSTACULO_RAIO
        self.rot_z = 0.0
        self.tempo = random.uniform(0.0, 6.28)
        self.y = CHAO_Y + self.raio
        self.z = 0.0

    def atualizar(self, dt, velocidade=VEL_JOGO):
        # desloc da direita para a esquerda)
        self.x -= velocidade * dt

        # rotacao da esfera enquanto rola
        self.rot_z += OBSTACULO_VEL_ROTACAO * dt

        # movimento de quicar (seno)
        self.tempo += dt
        angulo_quico = self.tempo * OBSTACULO_FREQ_QUICO
        onda_seno = abs(math.sin(angulo_quico))
        quico = onda_seno * OBSTACULO_AMPLITUDE_QUICO
        self.y = CHAO_Y + self.raio + quico

    @property
    def posicao(self):
        return (self.x, self.y, self.z)

    def saiu_da_tela(self):
        # testando pra ver se a esfera ja terminou de rolar e pode ser apagada
        return self.x < OBSTACULO_X_FIM 


class GerenciadorObstaculos:
    def __init__(self):
        self.obstaculos = []
        # tempo aleatorio p esfera nascer na cena
        self.tempo_proximo = random.uniform(OBSTACULO_INTERVALO_MIN, OBSTACULO_INTERVALO_MAX)

    def atualizar(self, dt, velocidade=VEL_JOGO):
        # passa a funcao atualizar nas esferas
        for obs in self.obstaculos:
            obs.atualizar(dt, velocidade)

        # exclui as esferas q ja sairam da tela
        self.obstaculos = [obs for obs in self.obstaculos if not obs.saiu_da_tela()]

        # controla a criacao das esferas e o tempo 
        self.tempo_proximo -= dt
        if self.tempo_proximo <= 0.0:
            self.obstaculos.append(Obstaculo())
            self.tempo_proximo = random.uniform(OBSTACULO_INTERVALO_MIN, OBSTACULO_INTERVALO_MAX)