# config.py — constantes compartilhadas (única fonte de verdade do "mundo")
# Unidades do mundo (SRU): 1 unidade = lado do cubo.
# Eixos: x para a direita, y para cima, z para o observador.
# Os objetos andam no sentido de x decrescente (direita -> esquerda).

import math

# --- Tela ---
LARGURA = 800
ALTURA = 320            # proporção 2,5:1, parecida com a Figura 2 do enunciado
FPS = 60

# --- Câmera (Bruninho): ortográfica, quase frontal, levemente de cima ---
CAM_VRP = (0.0, 2.0, 0.0)      # ponto de referência da vista
CAM_VUP = (0.0, 1.0, 0.0)
CAM_ELEVACAO_GRAUS = 20.0       # o quanto a câmera olha "de cima"
CAM_GIRO_GRAUS = 0.0            # leve giro lateral (mostra uma lateral do cubo)
JANELA_LARGURA = 20.0           # largura visível do mundo, em unidades

# --- Terreno e céu ---
Y_CHAO = 0.0
CHAO_X_MIN, CHAO_X_MAX = -16.0, 16.0
CHAO_Z_MIN, CHAO_Z_MAX = -3.0, 10.0
COR_CEU = (135, 206, 235)

# --- Cubo / T-Rex (Bruninho) ---
LADO_CUBO = 1.0
X_CUBO = -6.0
GRAVIDADE = 30.0                # unidades/s²
VEL_SALTO = 12.0                # altura máx = v²/(2g) = 2,4 ; tempo no ar = 0,8 s

# --- Obstáculos / esferas (Maila) ---
RAIO_ESFERA = 0.5
VEL_JOGO = 8.0                  # velocidade horizontal dos obstáculos (un/s)
X_SPAWN = 11.0                  # nascem à direita
X_DESPAWN = -11.0               # somem à esquerda
DIST_MIN_OBST = 9.0             # distância mínima entre esferas (permite o salto)
DIST_MAX_OBST = 16.0
ALTURA_QUICADA = 0.3            # extra: quicadas pequenas

# --- Sol (Maila) ---
RAIO_SOL = 0.5
VEL_SOL = 0.4                   # bem mais lento que VEL_JOGO
SOL_X_INICIO, SOL_X_FIM = 9.0, -9.0
SOL_Y = 6.0
SOL_Z = 5.0                     # na frente da cena, para iluminar as faces voltadas ao observador

# --- Constantes do obstaculos.py (Maila) ---
CHAO_Y = Y_CHAO
OBSTACULO_RAIO = RAIO_ESFERA
OBSTACULO_X_INICIO = X_SPAWN
OBSTACULO_X_FIM = X_DESPAWN
OBSTACULO_VEL_ROTACAO = math.degrees(VEL_JOGO / RAIO_ESFERA)  # graus/s, rolamento sem deslizar
OBSTACULO_AMPLITUDE_QUICO = ALTURA_QUICADA
OBSTACULO_FREQ_QUICO = 4.0
OBSTACULO_INTERVALO_MIN = 1.3   # segundos entre esferas
OBSTACULO_INTERVALO_MAX = 2.3