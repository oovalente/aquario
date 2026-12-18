# Etapa 3 — Água, iluminação e temas

Planejamento de 17/12/2026. A [direção artística](direcao-artistica.md) e o [relatório da Etapa 2](evidencias/etapa-2.5-a.md) orientam a comparação. Manter uma simulação para os 49 peixes e variar apenas a aparência. Preservar os arquivos originais de Shu Ding e registrar as adaptações no gerador e na procedência do motor.

## 3.1 — Água clara

### 3.1-A — Diagnóstico

No modo overlay, somar reflexos à base branca saturava as áreas claras. Nas duas referências fornecidas, a mediana da média RGB dos pixels claros e neutros foi 246,7 com agitação e 247 em calmaria. As referências usam outra composição e resolução. Esses números orientam o contraste, sem exigir correspondência pixel a pixel.

### 3.1-B — Contraste

O [acabamento da água](../src/water/clear.glsl) é ativado por clearWater na cena do Aquário. A inclinação ambiente e a simulada são projetadas em uma direção de luz. O resultado controla a diferença entre a crista branca e a face sombreada. Em uma superfície plana, a atenuação adicional vai a zero. O fundo continua #FFFFFF, sem textura, gradiente ou tonalidade jade.

### 3.1-C — Cáusticas e cintilação

A luz concentrada pelas ondas, os reflexos de sol e as partículas já calculados pelo motor reduzem localmente a atenuação. O cálculo reutiliza a passagem de composição existente. A refração, o relógio, os parâmetros físicos e a lógica dos peixes permanecem iguais.

### Verificação

O [teste](../tools/ondas.py) usa Chrome, DPR 1, semente 19 e passos de 1/60 s. Compara 798e55e e a adaptação atual nas atualizações 24, 48, 75 e 240. O ponteiro atravessa a água entre 25 e 48 e um impacto é aplicado em 49. A última captura observa a evolução após o impacto, sem exigir água imóvel. Nos oito pares, os 784 valores de desenho dos 49 peixes coincidiram. A cor CSS permaneceu branca.

| Cena | Branco puro antes → depois, 1000 × 600 | Antes → depois, 390 × 844 |
|---|---:|---:|
| Calma | 91,19% → 0,38% | 84,48% → 0,22% |
| Rastro | 90,30% → 1,65% | 84,70% → 1,88% |
| Impacto | 91,29% → 2,90% | 85,90% → 3,30% |
| Após o impacto | 91,25% → 3,30% | 87,20% → 3,33% |

A amostra usa média RGB de pelo menos 230 e diferença entre canais inferior a 10. A mediana durante a onda passou de 255 para 247,3 nas duas janelas. A métrica inclui objetos claros e não mede a cor CSS. [Antes](evidencias/ondas/antes.png) · [Calma](evidencias/ondas/calma.png) · [Impacto](evidencias/ondas/onda.png) · [Rastro em retrato](evidencias/ondas/retrato.png).

Com 49 peixes, Chrome 159 em Windows 11, Intel Iris Xe e DPR 1, medimos 30 s após 3 s de aquecimento. Em 1000 × 700 houve 60 FPS e máximo de 17,2 ms. Em 390 × 844 houve 59,23 FPS, 13 intervalos acima de 25 ms e quatro acima de 50 ms, com máximo de 84,4 ms. P95 de 16,9 ms nos dois formatos. Uma amostra em retrato no desktop não identifica a causa dos picos nem valida hardware móvel.

<a id="luz"></a>

## 3.2 — Luz e sombras

O [ajuste de iluminação](../src/fish/lighting.glsl) usa a direção refratada do sol e a orientação do corpo para sombrear os flancos. A compressão dos reflexos intensos preserva a proporção entre os canais de cor. Os raios e as raízes das nadadeiras das carpas recebem sombra sem aumentar a opacidade do véu. O [acabamento sobre branco](../src/water/clear.glsl) limita a luminosidade na área coberta pela sombra calculada pelo motor. A distância, a direção e a difusão continuam dependendo do motor original. O ajuste é habilitado apenas no lago com clearWater.

| Captura | Etapa 3.1-C | Etapa 3.2 |
|---|---|---|
| Calma | [Antes](evidencias/luz/1000-3.1-calma.png) | [Depois](evidencias/luz/1000-atual-calma.png) |
| Onda | [Antes](evidencias/luz/1000-3.1-onda.png) | [Depois](evidencias/luz/1000-atual-onda.png) |
| Retrato | [Antes](evidencias/luz/390-3.1-onda.png) | [Depois](evidencias/luz/390-atual-onda.png) |

Em calma a 1000 × 600, a média RGB na região sob a Tancho (x 698–754, y 135–160) passou de 238,9 para 227,5. Sob a Butterfly (x 218–274, y 382–409) passou de 221,3 para 212,9. São amostras locais da composição, incluindo a água.

No Chrome, o teste de ondas repetiu os quatro instantes da etapa anterior nas duas janelas. Os 784 valores de desenho coincidiram em cada comparação com 49a4efa e 798e55e. O CSS permaneceu #FFFFFF. Na água isolada sem peixes, folhas ou emissores de bolhas, a primeira comparação exata encontrou diferenças de um nível de 8 bits. O teste admite até um nível em no máximo 0,01% dos pixels. Na repetição final, 0, 2, 6 e 0 pixels de 600 mil diferiram em calma, rastro, impacto e retorno. A imersão excedeu o tempo limite durante testes simultâneos e passou isoladamente sem mudar o limite.

<a id="jade"></a>
## 3.3 — Jade profundo

Implementada em 17/12/2026. A prévia em `jade.html` usa a [prancha conceitual](conceitos/jade-profundo.png) como guia de luz e cor. A página inicial continua com fundo branco liso. Cada página escolhe a composição ao iniciar. A troca durante o nado fica para 3.4.

1. Distribuímos a luz difusa entre as margens (#042922) e o centro (#10574D). O relevo das ondas e a concentração de luz do motor modulam os reflexos. Reduzimos o brilho sobre os peixes.
2. Acrescentamos reflexo lateral nos prateados e luz de contorno nos Blue Tangs. Preservamos os pigmentos das carpas e os cálculos de movimento.
3. Geramos imagens de repouso ampla, quadrada e vertical. Veja [água calma](evidencias/jade/1000-jade-calma.png), [onda](evidencias/jade/1000-jade-onda.png) e [onda em retrato](evidencias/jade/390-jade-onda.png).

No Chrome, `python tools/ondas.py` comparou calma, rastro, impacto e retorno em 1000 × 600 e 390 × 844. Os 784 valores de desenho dos 49 peixes coincidiram em cada amostra entre a revisão 83915ee, o claro e o Jade. O verde mediano do centro superou o das bordas nas oito amostras escuras. Em repouso horizontal, as medianas RGB foram (15, 83, 73) e (7, 50, 42).

No claro, os programas enviados ao WebGL foram idênticos aos de 3.2. As capturas em calma coincidiram. Em movimento, até 94 pixels na horizontal e 82 na vertical variaram um nível em 255. O primeiro limite experimental de 0,01% foi excedido. Passamos a exigir igualdade do código gráfico e diferença máxima de um nível por canal, registrando a contagem. O teste anterior de água isolada mantém o limite original. A causa da variação residual não foi isolada.

<a id="troca"></a>
## 3.4 — Troca de tema

Implementada em 17/12/2026. Pressione **T** ou acione o nome do tema de destino no rodapé com toque, clique ou teclado. A ação funciona nas duas páginas. Em repouso, muda a imagem responsiva sem iniciar o motor. A escolha permanece ao encerrar e reiniciar com W. Ao recarregar, vale o tema inicial da página.

O controlador informa a escolha ao adaptador. O motor prepara os programas gráficos de peixes e composição dos dois temas no mesmo contexto WebGL2. Durante o nado, o próximo quadro usa o outro par de programas. Na pausa, o motor reutiliza os dados do último quadro com intervalo zero e mantém as perturbações pendentes. A troca dispensa animação de transição e preserva o repouso inicial com movimento reduzido.

`python tools/imersao.py` exercita as duas páginas com teclado e toque emulado no Chrome. Nos quatro cenários, a pausa conservou o contexto, o relógio, os dados de desenho dos peixes e grãos e os impactos pendentes. Na volta ao tema inicial, a diferença máxima nas capturas foi de um nível por canal em 255.

Em `python tools/ondas.py`, comparamos 240 quadros de simulação com a revisão 9954d1f, com alimento no quadro 16, impacto no 49 e trocas nos quadros 18, 43, 50 e 90. Os dados de desenho dos 49 peixes e dos grãos coincidiram nos quadros 24, 48, 75 e 240 em 1000 × 600 e 390 × 844. O teste não mede a duração da troca em hardware físico.

Compare o mesmo instante pausado em [Branco liso](evidencias/troca/claro.png) e [Jade profundo](evidencias/troca/jade.png), após agitar a água e clicar no nome do tema.

## 3.5 — Validação

[Relatório, capturas e medições de 17/12/2026](evidencias/etapa-3-5/README.md). Os dois temas atingiram a meta local de 60 FPS. A troca conservou o estado dos peixes, a comida e a textura de simulação da água. O desempenho em celular real e a avaliação visual pelo usuário permanecem pendentes.

### Critérios de verificação

- Comparar a mesma cena congelada nos dois temas. Conferir 49 IDs e igualdade de posições, velocidades, fases, comida, ondas e pausa antes e após a troca. Voltar ao branco sem resíduo verde.
- Testar troca em movimento, após alimentação, durante uma onda, em pausa e com a aba suspensa. Conferir reinício, redimensionamento e indisponibilidade de WebGL2.
- Repetir as regressões da Etapa 2 e medir cada tema por 30 s após aquecimento. Registrar dispositivo, navegador, resolução, DPR, média e percentil 95. Metas de 60 FPS no desktop e pelo menos 30 FPS em celular real. Registrar o que permanecer sem medição.
- Guardar comparações de repouso e movimento e indicar limitações. A integração definitiva dos controles segue na Etapa 4.
