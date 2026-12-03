**Universidade Estadual do Oeste do Paraná (UNIOESTE)**  
**Campus Universitário de Cascavel**  
**Curso:** Ciência da Computação  
**Disciplina:** Computação Gráfica  
**Professor:** Adair Santa Catarina  

## Integrantes do Grupo

* **Bruno Henrique de David Glixinski**
* **Maila Alves Furtado de Melo**

---

## 1. Sobre o Projeto

Aplicação gráfica tridimensional inspirada no jogo *T-Rex Game* (*Chrome Dino*), desenvolvida em Python com os algoritmos e conceitos estudados na disciplina de Computação Gráfica.

O projeto constrói uma cena 3D interativa composta por primitivas geométricas simples: o personagem (T-Rex) é um cubo, os obstáculos ("cactos") são esferas facetadas, o terreno é um plano e o Sol é uma esfera amarela que se move devagar e serve de fonte de luz. O foco está no pipeline gráfico 3D, nas transformações geométricas, na visibilidade, na rasterização, na iluminação, na animação independente de FPS e na detecção de colisões.

A biblioteca `pygame` é usada apenas para abrir a janela, ler o teclado, controlar o tempo, escrever o texto da pontuação e exibir o quadro final. Projeção, transformações, visibilidade, iluminação e preenchimento de polígonos foram implementados pelo grupo.

---

## 2. Estrutura do Repositório

```text
trex3d/
├── main.py           # Ponto de entrada: janela, eventos, delta time, desenho da cena e da pontuação
├── config.py         # Constantes globais: cena, câmera, física, obstáculos e Sol
├── jogo.py           # Estados do jogo (início, jogando, fim), salto e reinício
├── obstaculos.py     # Geração contínua, movimento, rotação e quicadas das esferas
├── colisao.py        # Colisão entre o cubo e as esferas
├── pontuacao.py      # Pontuação por tempo de sobrevivência e recorde
├── sol.py            # Movimento contínuo do Sol e posição da fonte de luz
├── render.py         # Desenho dos objetos (transformação, visibilidade, iluminação e preenchimento)
├── pipeline.py       # Pipeline de visualização de Alvy Ray Smith (SRU → SRC → SRN → SRT)
├── matriz.py         # Matrizes 4x4 homogêneas: translação, rotação e escala
├── vetor.py          # Álgebra vetorial 3D (produto escalar, vetorial, normalização)
├── malha.py          # Malhas 3D: cubo, esfera facetada e plano, com cálculo das normais
├── fillpoly.py       # Rasterização e preenchimento de polígonos (tabela de arestas e spans)
├── iluminacao.py     # Iluminação ambiente, difusa e especular
├── visibilidade.py   # Ocultação de faces traseiras pelo cálculo da normal
└── readme.md         # Este arquivo
```

---

## 3. Conceitos de Computação Gráfica Aplicados

* **Modelagem 3D:** objetos representados por malhas poligonais (cubo, esferas por aproximação planar com poucas faces, plano para o terreno e cactos de fundo feitos de caixas).
* **Transformações geométricas:** matrizes 4x4 homogêneas de translação, rotação e escala, compostas na ordem T · R · S. Os cactos de fundo aparecem em escalas diferentes.
* **Projeção e câmera:** câmera fixa, projeção ortográfica em vista predominantemente frontal (elevação de 20° para o terreno ficar visível), seguindo o pipeline de Alvy Ray Smith.
* **Visibilidade e rasterização:** faces de costas para o observador são descartadas pelo cálculo da normal, e as faces visíveis são preenchidas pelo algoritmo Fillpoly (`fillpoly.py`).
* **Iluminação e sombreamento:** fonte de luz na posição do Sol, com componentes ambiente, difusa e especular, e **sombreamento constante** (uma cor por face). A iluminação das faces muda conforme o Sol se move.
* **Animação:** todas as atualizações usam o tempo decorrido (`dt`, em segundos), sem depender da taxa de quadros. O Sol se move de forma independente e mais lenta que os obstáculos.
* **Detecção de colisões:** teste entre a esfera e o ponto do cubo mais próximo do seu centro.
* **Extras:** rotação das esferas (rolamento), quicadas, pontuação por tempo e cactos de fundo em escalas diferentes.

---

## 4. Pré-requisitos

* **Python** 3.12 (versão testada) ou superior.
* **pygame** (única dependência externa).

---

## 5. Instalação e Execução

### 5.1. Obter o código

```bash
git clone https://github.com/brunoglixinski/trex3d.git
cd trex3d
```

Ou extraia o `.zip` entregue e abra a pasta do projeto no terminal.

### 5.2. Ambiente virtual (opcional)

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 5.3. Instalar a dependência

```bash
pip install pygame
```

### 5.4. Executar

**Linux / macOS:**
```bash
python3 main.py
```

**Windows:**
```powershell
python main.py
```

---

## 6. Sobre o executável

A aplicação é entregue como código-fonte executado pelo interpretador Python, com as instruções acima. Caso seja necessário um executável, ele pode ser gerado no sistema em que será usado (um executável do Windows não roda no Linux):

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole main.py
```

O arquivo gerado fica na pasta `dist/`.

---

## 7. Controles e Como Jogar

| Tecla | Ação |
| :--- | :--- |
| `Barra de espaço` | Inicia o jogo, faz o cubo saltar e reinicia após o fim de jogo |

* O jogo termina quando o cubo colide com uma esfera. Pressione a barra de espaço novamente para reiniciar.
* A pontuação (tempo de sobrevivência) e o recorde aparecem no canto superior direito.
* Para sair, feche a janela.

---

## 8. Observações

O relatório técnico acompanha a entrega. Foi utilizada uma ferramenta de IA como apoio (explicação de conceitos, revisão de trechos e redação da documentação), com autorização do professor da disciplina, conforme descrito no relatório.