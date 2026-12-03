from config import VEL_SOL, SOL_X_INICIO, SOL_X_FIM, SOL_Y, SOL_Z

class Sol:
    def __init__(self):
        self.x = SOL_X_INICIO

    def atualizar(self, dt):
        # move o sol da direita (9.0) para a esquerda (-9.0)
        self.x -= VEL_SOL * dt
        
        # qnd sai pela esquerda, volta pro comeco a direita
        if self.x < SOL_X_FIM:
            self.x = SOL_X_INICIO

    @property
    def posicao(self):
        return (self.x, SOL_Y, SOL_Z)