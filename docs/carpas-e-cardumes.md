# Etapa 2 — Carpas e cardumes

A população e a referência visual até a Etapa 2.2.2 estão disponíveis. As etapas seguintes permanecem propostas. Avaliar [RF-03, RF-04 e RF-13](requisitos.md#6-requisitos-funcionais) com a luz atual do laboratório. A [direção artística](direcao-artistica.md) orienta as silhuetas e proporções.

## 2.1 — População

![Captura da aplicação com cinco carpas e oito peixes pequenos](../assets/populacao.png)

Em 16/12/2026, o laboratório passou a usar [13 indivíduos](../src/fish/population.mjs). A base da Kohaku é 120 px CSS. As demais usam as proporções de comprimento das fichas. Os peixes pequenos medem de 26 a 33 px. As sementes selecionam variantes existentes. A cobertura de vermelho da Kohaku e a leitura das nadadeiras claras ainda precisam de avaliação artística.

No Chrome local, o [teste de população](../tools/populacao.py) conferiu 13 IDs, 208 valores reservados, os atributos escritos por ordem de profundidade, três inicializações, pausa e redimensionamento. Sem lista, cinco peixes ainda produzem uma carpa, três pequenos e um Blue Tang. O teste de gestos registrou dez grãos consumidos. Em 50 ciclos, as cinco coletas mantiveram um documento e 33 ouvintes. O heap passou de 2.424.356 para 2.512.176 bytes. Não foram medidas a fluidez da nova população ou a memória gráfica.

As [cinco fichas técnicas e artísticas](fichas-carpas.md) detalham proporções, pigmentação, personalidade, ritmo e respostas a estímulos. São alvos para os experimentos das subetapas 2.2 a 2.5.

Começar com cinco carpas e oito peixes prateados em um grupo. Comparar com cinco carpas sozinhas e com grupos de 12 e 15. A espécie dos pequenos e a quantidade final ficam abertas.

A aplicação define o elenco. O adaptador valida identificadores únicos e calcula o total antes de reservar espaço gráfico. Usar a distribuição original de `populate` quando o elenco estiver ausente, preservando os testes da prova. Manter o [original](../vendor/underwater/ORIGIN.md) intacto e gerar a adaptação.

Separar perfil compartilhado, identidade individual e estado momentâneo. A ordem de desenho muda com a profundidade. Associar os traços ao identificador do animal. Reiniciar deve preservar o elenco. Repetir trajetórias em testes também exige controlar tempo, estímulos e sorteios do movimento.

## 2.2 — Anatomia e aparência

<a id="referencias"></a>

### 2.2.1 — Referências e comparações visuais

Em 17/12/2026, registramos a aparência do commit afad305 antes de alterar proporções. A [página de comparação](http://127.0.0.1:8765/comparacao.html) reúne as cinco pranchas, quatro capturas WebGL por indivíduo e notas de leitura. Selecione uma imagem para ampliar. O aumento de 3× das capturas amplia os pixels existentes. A prancha orienta a composição e a [ficha](fichas-carpas.md) define as proporções relativas.

O [script de captura](../tools/comparar_carpas.py) intercepta o módulo adaptado somente no navegador de teste. Usa a população atual, pausa o motor antes da animação e envia ao desenho a linha de dados de uma carpa por vez. O [registro dos perfis](evidencias/carpas-2.2.1/perfis.json) conserva ID, variedade, semente, comprimento base e nadadeiras longas. Não há peixes vizinhos, plantas, comida ou estímulos.

- Chrome 159.0.8154.59, janela de 180 × 230 px, densidade 1, cabeça para cima, posição (90, 80) e profundidade 0,5.
- Tempo gráfico fixo em 1, peitorais em 0,8, oscilação desligada. Curvatura 0 ou 1. As poses controladas isolam a silhueta e não avaliam o nado.
- A mesma iluminação incide sobre fundos CSS branco (#ffffff) e jade (#103f38). O jade é um teste de contraste. O tema escuro completo fica para a Etapa 3. A prancha conserva o Marfim histórico.
- Com o servidor do README ativo, execute `python tools/comparar_carpas.py --anterior` para conferir os 20 PNGs e o arquivo de perfis byte a byte. Para gerar outra série, acrescente `--saida resultados-locais/nova-serie` com um diretório inexistente. Preserve a referência durante as próximas etapas.
- A repetição no mesmo Chrome foi idêntica. Outro navegador, GPU ou codificador PNG pode produzir diferenças. Examine as imagens antes de concluir que houve regressão. A página carregou as 25 imagens, sem rolagem horizontal, com ampliação e fechamento por Esc em 390, 768, 1120 e 1440 px de largura.

### 2.2.2 — Anatomia individual

Os [perfis anatômicos](../src/fish/anatomy.glsl) usam a meia largura de referência da Kohaku (0,135 × 120 px). O desenho divide a meia largura desejada pelo comprimento base de cada peixe antes de aplicar a escala. Assim, a Tancho e a Ogon podem ter o mesmo comprimento e larguras diferentes. As fichas definem as proporções. As posições dos ombros e a abertura das nadadeiras são escolhas iniciais de calibração a partir das pranchas.

| Carpa | Base (px) | Tronco máximo (px) | Largura relativa | Ajuste visual |
| --- | ---: | ---: | ---: | --- |
| Kohaku | 120 | 32,4 | 100% | Ombros a 30% e cauda menos bifurcada |
| Tancho | 126 | 30,78 | 95% | Ombros a 32%, flancos estreitos e peitorais finas |
| Sanke | 114 | 31,752 | 98% | Ombros a 29%, pedúnculo curto e bifurcação marcada |
| Ogon | 126 | 34,992 | 108% | Ombros a 26%, cabeça cheia e afunilamento gradual |
| Butterfly | 114 | 30,78 | 95% | Ombros a 31,5%, peitorais longas e extensão nominal de 161,88 px com véu |

O [teste de anatomia](../tools/anatomia.py) executou a função de largura na GPU em 861 pontos por peixe. Os valores da tabela representam a largura máxima do tronco sem nadadeiras, antes da perspectiva. Em movimento a projeção varia. O desenho e a sombra usam a mesma forma. A pigmentação acompanha o contorno novo com as mesmas sementes e funções de cor.

A [segunda série](evidencias/carpas-2.2.2/perfis.json) mantém as poses da primeira. No Chrome local, `python tools/comparar_carpas.py` reproduziu as 20 capturas atuais. Com `--anterior`, os perfis individuais são desligados e as 20 capturas antigas foram reproduzidas. As 45 imagens do comparador abriram em 390, 768, 1120 e 1440 px. O fundo jade continua provisório. A baixa visibilidade das nadadeiras claras sobre branco e a distribuição das manchas ficam para a calibração de aparência.

### Alvos para as próximas subetapas

| Indivíduo proposto | Sinal visual | Ritmo a experimentar |
| --- | --- | --- |
| Kohaku | Grandes manchas vermelhas sobre branco | Arcos longos e pausas de observação |
| Tancho | Coroa vermelha isolada | Deslizamentos longos |
| Sanke | Manchas pretas e vermelhas | Impulsos curtos frequentes |
| Ogon | Dourado metálico | Ritmo regular em maior profundidade |
| Butterfly platinada | Corpo claro e nadadeiras longas | Curvas abertas e cauda fluida |

O [shader](../vendor/underwater/original/underwater.js#L581) escolhe o padrão pela semente. Começar com sementes visuais fixas, isolando a variação do movimento. Butterfly é uma variação anatômica combinável com Ogon platinada.

Comparar a mesma pigmentação com nadadeiras comuns e longas. Depois variar comprimento, largura, abertura da cauda e amplitude da coluna separadamente. Conferir silhuetas e sombras em curvas. A cauda longa ultrapassa o comprimento de referência, o que exige conferir margens e distâncias entre animais.

## 2.3 — Nado individual

Reutilizar exploração, impulso, deslizamento, repouso, fuga e alimentação. Variar energia pelos intervalos de impulso, sensibilidade pelo raio e recuperação do susto e curiosidade pela tendência a parar e observar. Aproximação deliberada do cursor exigiria uma regra adicional.

Comparar repouso, onda próxima, alimentação e onda durante a busca. A fuga forte deve interromper a busca, respeitar as bordas e terminar. Reavaliar se ainda há alimento antes de retomar. Trocar os pontos de partida para verificar se as diferenças acompanham o indivíduo.

## 2.4 — Cardume

Reaproveitar o perfil de sardinha e seu destino compartilhado. Ajustar separação para evitar sobreposição, alinhamento para coordenar curvas e coesão para reunir o grupo. Observar desvios diante das carpas e a resposta a uma onda lateral. Manter a alimentação das carpas. Vários grupos independentes exigiriam destinos e vizinhanças por grupo.

## 2.5 — Critérios de saída

- Reiniciar e conferir contagem, marcas e nadadeiras. Seguir cada carpa durante cruzamentos sem rótulos, inclusive após pausa e redimensionamento.
- Registrar vídeos de reta, curva, repouso, alimentação e recuperação. Repetir uma onda no mesmo ponto, observando distância entre vizinhos, tempo de reagrupamento e indivíduos isolados.
- Comparar as quatro populações no mesmo ambiente. Registrar dimensões, densidade de pixels, sementes, duração, média e percentil 95 dos intervalos entre quadros. Repetir em retrato e reexecutar as regressões da Etapa 1.1.
- Escolher a menor população que forme um grupo reconhecível sem encobrir as carpas. Documentar limitações. A calibração de luz e temas pertence à Etapa 3.
