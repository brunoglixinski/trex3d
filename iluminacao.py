#iluminacao phong: luz ambiente, difusa e especular

from vetor import subtrai, escala_vetor, produto_escalar, normaliza

def cor_face(normal, ponto, pos_luz, dir_observador, material):
    # vetor L - aponta do centro da face até o sol
    L = normaliza(subtrai(pos_luz, ponto))   

    # luz difusa 
    LD = produto_escalar(normal, L)
    # escolhe o maior entre 0.0 e LD => LD dando negativo prejudicaria a LA, entao mesmo dando
    # negativo, o maior ali na funcao max será 0.0, evitando isso
    difusa = max(0.0, LD) 
    
    # luz especular
    especular = 0.0
    if LD > 0.0:
        # vetor R = 2*(N . L)*N - L
        aux = escala_vetor(2.0 * LD, normal)    # calcula 2 * (N . L) * N
        R = normaliza(subtrai(aux, L))   # subtrai L e normaliza
        ro = produto_escalar(R, dir_observador) # intensidade do brilho no olho do obs
        especular = max(0.0, ro) ** material["brilho"] # foco do ponto de brilho
        
    # intensidade total - somando as iluminacoes
    ka = material["ka"]
    kd = material["kd"]
    ks = material["ks"]
    
    cor_final = []
    for c in material["cor"]:
        intensidade = c * (ka + kd * difusa) + 255.0 * ks * especular
        valor_int = int(round(intensidade)) # p n dar erro no pygame
        lim_rgb = max(0, min(255, valor_int)) # lim de 0 a 255 do rgb
        cor_final.append(lim_rgb)
        
    return tuple(cor_final)