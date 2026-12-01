from vetor import subtrai, escala_vetor, produto_escalar, produto_vetorial, normaliza
from matriz import identidade, multiplica, aplica, translacao

def base_ocular(vrp, p, vup):
    sub = subtrai(p, vrp)
    n = normaliza(sub)

    proj = produto_escalar(vup, n)
    v_raw = subtrai(vup, escala_vetor(proj, n))
    v = normaliza(v_raw)

    u = produto_vetorial(n, v)

    return u, v, n

def matriz_A(vrp):
    x, y, z = vrp
    return translacao(-x, -y, -z)

def matriz_B(u, v, n):
    return[[u[0], u[1], u[2], 0],
           [v[0], v[1], v[2], 0],
           [n[0], n[1], n[2], 0],
           [0, 0, 0, 1]]

def matriz_C(cu, cv, dp):
    return [[1, 0, -cu/dp, 0],
           [0, 1, -cv/dp, 0],
           [0, 0, 1, 0],
           [0, 0, 0, 1]]

def matriz_Nor(su, sv, near, far):
    return [[1/su, 0, 0, 0],
           [0, 1/sv, 0, 0],
           [0, 0, 1/(far - near), -near/(far - near)],
           [0, 0, 0, 1]]

def matriz_J():
    return [[1, 0, 0, 0],
           [0, -1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]]

def matriz_K():
    return [[0.5, 0, 0, 0.5],
           [0, 0.5, 0, 0.5],
            [0, 0, 1, 0],
            [0, 0, 0, 1]]

def matriz_L(umin, umax, vmin, vmax):
    return [[(umax - umin), 0, 0, umin],
           [0, (vmax - vmin), 0, vmin],
            [0, 0, 1, 0],
            [0, 0, 0, 1]]

def matriz_M():
    return [[1, 0, 0, 0.5],
           [0, 1, 0, 0.5],
            [0, 0, 1, 0],
            [0, 0, 0, 1]]

def matriz_pipeline(vrp, p, vup, su, sv, near, far, umin, umax, vmin, vmax, cu=0, cv=0, dp=1):
    u, v, n = base_ocular(vrp, p, vup)
    A = matriz_A(vrp)
    B = matriz_B(u, v, n)
    C = matriz_C(cu, cv, dp)
    Nor = matriz_Nor(su, sv, near, far)
    J = matriz_J()
    K = matriz_K()
    L = matriz_L(umin, umax, vmin, vmax)
    M = matriz_M()

    return multiplica(M, multiplica(L, multiplica(K, multiplica(J, multiplica(Nor, multiplica(C, multiplica(B, A)))))))