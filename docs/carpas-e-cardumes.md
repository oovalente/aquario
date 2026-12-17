# Etapa 2 — Carpas e cardumes

A população ativa chegou a 49 indivíduos na Etapa 2.4.1-C e foi testada na 2.4.1-D. As etapas seguintes permanecem propostas. Avaliar [RF-03, RF-04 e RF-13](requisitos.md#6-requisitos-funcionais) com a luz atual do laboratório. A [direção artística](direcao-artistica.md) orienta as silhuetas e proporções.

## 2.1 — População

![População atual com oito carpas, seis Blue Tangs e 35 prateados](../assets/populacao.png)

Em 16/12/2026, o laboratório passou a usar [13 indivíduos](../src/fish/population.mjs). A base da Kohaku é 120 px CSS. As demais usam as proporções de comprimento das fichas. Os peixes pequenos medem de 26 a 33 px. As sementes selecionam variantes existentes. A cobertura de vermelho da Kohaku e a leitura das nadadeiras claras ainda precisam de avaliação artística.

No Chrome local, o [teste de população](../tools/populacao.py) conferiu 13 IDs, 208 valores reservados, os atributos escritos por ordem de profundidade, três inicializações, pausa e redimensionamento. Sem lista, cinco peixes ainda produzem uma carpa, três pequenos e um Blue Tang. O teste de gestos registrou dez grãos consumidos. Em 50 ciclos, as cinco coletas mantiveram um documento e 33 ouvintes. O heap passou de 2.424.356 para 2.512.176 bytes. Não foram medidas a fluidez da nova população ou a memória gráfica.

As [cinco fichas técnicas e artísticas](fichas-carpas.md) detalham proporções, pigmentação, personalidade, ritmo e respostas a estímulos. São alvos para os experimentos das subetapas 2.2 a 2.5.

Esta composição de 13 indivíduos serve de referência para medir o impacto da ampliação prevista na Etapa 2.4.1.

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

A [segunda série](evidencias/carpas-2.2.2/perfis.json) mantém as poses da primeira. No Chrome local, `python tools/comparar_carpas.py --anatomia` reproduziu as 20 capturas da Etapa 2.2.2. Com `--anterior`, os perfis individuais são desligados e as 20 capturas antigas foram reproduzidas. As 45 imagens do comparador abriram em 390, 768, 1120 e 1440 px. O fundo jade continua provisório. A baixa visibilidade das nadadeiras claras sobre branco e a distribuição das manchas ficam para a calibração de aparência.

### 2.2.3 — Pigmentação da Kohaku e da Tancho

O [desenho das marcas](../src/fish/pigment.glsl) usa coordenadas do corpo para que o padrão acompanhe a curva. A [população](../src/fish/population.mjs) seleciona o pigmento por indivíduo sem trocar sementes, anatomia ou nado.

- Kohaku recebeu quatro ilhas assimétricas de vermelhão sobre branco quente. A irregularidade acompanha as escamas e o vermelho termina antes da raiz da cauda.
- Tancho recebeu uma coroa de raio uniforme entre os olhos. O branco perolado ganha sombra fria nos flancos para destacar o contorno sobre branco.

A opção Kohaku e Tancho mostra a série de pigmentação, com as duas pranchas e 16 capturas de antes e depois. A opção Anatomia conserva a comparação anterior. Com o servidor ativo, `python tools/comparar_carpas.py --kohaku-tancho` verifica as [oito imagens novas](evidencias/carpas-2.2.3/perfis.json) e compara as outras 12 diretamente com a série 2.2.2. No Chrome local, as 12 foram idênticas. Nas oito imagens novas, a contagem de regiões conectadas com vermelho mais de 60 níveis acima do verde e do azul resultou em quatro por pose da Kohaku e uma por pose da Tancho, nos dois fundos. Essa leitura cobre apenas as poses fixas.

### 2.2.4 — Pigmentação tricolor da Sanke

A [ficha e a prancha](fichas-carpas.md#koi-03--sanke--exploradora) orientaram a distribuição das cores. Mantivemos o focinho e a raiz da cauda claros. As duas manchas vermelhas dianteiras formam uma diagonal nos ombros. Uma faixa branca separa esse conjunto das duas manchas menores. Seis acentos pretos acompanham o dorso e as escamas em coordenadas locais. A luz pode clarear parte das marcas durante uma curva.

O comparador mantém a opção Sanke. O antes reutiliza as imagens da Etapa 2.2.2, idênticas na 2.2.3. A [nova série](evidencias/carpas-2.2.4/perfis.json) guarda quatro capturas e os perfis. Com o servidor ativo, `python tools/comparar_carpas.py --sanke` verifica esses arquivos e confere as outras 16 capturas diretamente contra as referências anteriores.

No Chrome local, a primeira série em curva diferiu das seguintes em um nível de verde no pixel (110, 76) em ambos os fundos. As duas repetições concordaram. Guardamos os PNGs reproduzidos e confirmamos a igualdade byte a byte em nova execução, sem tolerância adicional.

### 2.2.5 — Acabamento metálico da Ogon dourada

A [prancha](conceitos/carpas/koi-04-ogon-dourada.png) orientou o [material individual](../src/fish/ogon.glsl). A cor varia do ouro luminoso no dorso ao âmbar nos flancos. A borda da escama é mais escura e rugosa que o centro. Os parâmetros de reflexão metálica (0,48), rugosidade (0,32 a 0,41), inclinação das escamas (0,73) e brilho da película (0,78) são escolhas artísticas iniciais. A cauda e as nadadeiras recebem dourado e conservam a transparência do motor. A luz global permanece igual.

A opção Ogon preserva a comparação dourada. A referência da Etapa 2.2.2 permaneceu igual até a 2.2.4. A [série atual](evidencias/carpas-2.2.5/perfis.json) registra quatro PNGs e os cinco perfis. Rode `python tools/comparar_carpas.py --ogon` para conferir também as 16 imagens das outras carpas.

Na pose reta sobre branco, a diferença média absoluta de luminosidade entre pixels horizontais vizinhos passou de 10,2 para 21,3 na região central das escamas. Usamos x de 82 a 97 contra x+1 e y de 69 a 96, com 0,299 R + 0,587 G + 0,114 B em escala de 0 a 255. É um indicador local de contraste nessa pose. A apreciação dos reflexos em movimento ainda depende de revisão visual.

As quatro imagens da Ogon coincidiram byte a byte em capturas repetidas no Chrome. Houve divergência intermitente na Sanke em curva em ambas as séries, como no estudo anterior. As verificações finais passaram sem alterar a tolerância ou substituir evidências antigas.

### 2.2.6 — Butterfly platinada

A [prancha](conceitos/carpas/koi-05-butterfly-platinada.png) orientou o alongamento das peitorais e pélvicas, a cauda arredondada e os raios translúcidos. Mantivemos o comprimento base de 114 px e a extensão nominal de 161,88 px. O [véu](../src/fish/veil.glsl) varia a largura, o contorno e a transparência de cada dobra em coordenadas locais. A fase varia da raiz à ponta. A abertura responde à posição das peitorais e à inclinação do corpo. A sombra usa a mesma cobertura. A [platina](../src/fish/platinum.glsl) combina dorso branco frio, flancos cinza-azulados e bordas de escama mais escuras.

A opção Butterfly preserva o estudo dos véus. A imagem anterior permaneceu igual da 2.2.2 à 2.2.5. A [nova série](evidencias/carpas-2.2.6/perfis.json) contém quatro capturas em branco e jade de teste. O comando `python tools/comparar_carpas.py --butterfly` confere também as outras 16 contra suas referências. Na preparação, a Sanke variou novamente um nível de verde no pixel (110, 76) em curva. As verificações finais das séries 2.2.5 e 2.2.6 passaram sem mudar a tolerância.

No Chrome, observamos oito fases em curva intermediária (0,55) com a oscilação principal da coluna desligada e avanço de π/4 nas fases das nadadeiras e do corpo. Os oito quadros foram distintos. Ao chegar a 2π, a ponta e a sombra ainda diferiam do quadro inicial. A deformação original da cauda usa também 0,8 vezes a fase do corpo. As dobras são uma aproximação procedural da prancha. Em branco, as pontas ficam mais sutis que no jade.

### 2.2.7 — Harmonização e validação visual

O [acabamento comum](../src/fish/harmony.glsl) reforça o volume dos flancos e o contraste das membranas claras. Preserva a temperatura mais quente da Kohaku e da Sanke, a coroa e o branco perolado da Tancho e o tom frio da Butterfly. Reduz a saturação e a intensidade dos reflexos do ouro. São escolhas de calibração visual. As marcas, a anatomia, as fases de nado e o cardume permanecem iguais.

No [comparador](http://127.0.0.1:8765/comparacao.html), Conjunto mostra as cinco carpas na mesma escala. Alterne branco e jade de teste, reta e curva. Ocultar nomes esconde também as fichas individuais. A ordem permanece fixa. Desmarque a opção para comparar as pranchas. A linha anterior reúne os últimos PNGs de cada carpa até 2.2.6. A [nova série](evidencias/carpas-2.2.7/perfis.json) inclui 20 PNGs próprios.

No Chrome, `python tools/harmonia.py` verificou seis opções, quatro larguras (390, 768, 1120 e 1440 px), ampliação, ocultação e combinações de pose e fundo. Medimos a distância média ao branco (255 menos a luminosidade ponderada RGB) na mesma área de 12 × 9 pixels da cauda clara de cada carpa, em pose reta no branco. Valores maiores indicam mais contraste local.

| Carpa | Antes | Agora |
| --- | ---: | ---: |
| Kohaku | 0,3 | 15,4 |
| Tancho | 10,7 | 18,3 |
| Sanke | 0,0 | 10,0 |
| Butterfly | 22,4 | 29,7 |

A cauda dourada foi avaliada visualmente. A métrica cobre somente as regiões amostradas e não mede reconhecimento durante cruzamentos. `python tools/comparar_carpas.py` reproduziu a série atual e `--butterfly` reproduziu a anterior. O jade continua provisório. A validação em aparelho móvel físico permanece pendente.

### Referências de ritmo para a Etapa 2.3

| Indivíduo proposto | Sinal visual | Ritmo a experimentar |
| --- | --- | --- |
| Kohaku | Grandes manchas vermelhas sobre branco | Arcos longos e pausas de observação |
| Tancho | Coroa vermelha isolada | Deslizamentos longos |
| Sanke | Manchas pretas e vermelhas | Impulsos curtos frequentes |
| Ogon | Dourado metálico | Ritmo regular em maior profundidade |
| Butterfly platinada | Corpo claro e nadadeiras longas | Curvas abertas e cauda fluida |

O [shader](../vendor/underwater/original/underwater.js#L581) escolhe o padrão pela semente. Começar com sementes visuais fixas, isolando a variação do movimento. Butterfly é uma variação anatômica combinável com Ogon platinada.

Comparar a mesma pigmentação com nadadeiras comuns e longas. Depois variar comprimento, largura, abertura da cauda e amplitude da coluna separadamente. Conferir silhuetas e sombras em curvas. A cauda longa ultrapassa o comprimento de referência, o que exige conferir margens e distâncias entre animais.

## 2.3 — Susto e alimentação

O nado espontâneo foi aprovado. As sugestões anteriores de variar ritmo e personalidade ficam fora desta etapa.

### 2.3.1 — Diagnóstico

A proximidade do cursor parado bastava para disparar fuga. A reação podia trocar o destino de exploração e alterava diretamente a profundidade desejada. O motor já reduz a fuga gradualmente e limita a repetição da arrancada.

### 2.3.2 — Susto das cinco carpas

O [ajuste](../src/fish/fright.js) considera o estímulo local mais forte. Ignora o salto inicial do ponteiro e reduz sua influência até zero após um segundo parado. Abaixo de 0,32 de intensidade há apenas desvio. Acima ou no limiar, quando disponível, a arrancada orienta a carpa para longe do estímulo com preferência pelo interior perto das bordas. A virada e a flexão dependem do rumo atual. Por 0,75 s a fuga acrescenta uma direção que perde força e um alvo temporário de profundidade. O destino normal continua disponível. A proteção de cinco segundos contra o cursor após alimentar permanece.

O [teste](../tools/susto.py) compara o motor adaptado com f34ad3c no Chrome. Com a mesma sequência aleatória, os 16 valores de desenho por peixe coincidiram nos 3.600 quadros a 60 Hz simulados, sem estímulos externos. A cerca de 32 px da primeira carpa, o valor interno de fuga após um quadro passou de 0,71 para 0 com cursor parado, de 0,81 para 0 a 80 px/s e de 1,49 para 1,09 a 1.100 px/s.

Para cada carpa isolada a 30, 60 e 120 Hz simulados, verificamos intensidade, mergulho, afastamento, recuperação, direção inicial no canto superior esquerdo e impactos repetidos. Isso não mede desempenho gráfico nem garante que toda trajetória evite a borda. Avaliar manualmente a naturalidade no lago.

### 2.3.3 — Alimentação das cinco carpas

O [seletor](../src/fish/feeding.js) considera apenas grãos que já entraram na água e estão a menos de 560 px da boca. A cada quadro, ordena os pares carpa–grão por distância, diferença de profundidade e preferência pelo alvo anterior, equivalente a 65% do comprimento da carpa. Aceita os pares na ordem, sem repetir carpa ou grão. A reserva acompanha o objeto, mesmo quando outro grão é removido. Isso reduz a disputa pelo mesmo grão, mas várias carpas ainda podem convergir para uma porção.

Durante a busca, a velocidade tende a 1,27 vezes o cruzeiro a um comprimento ou mais e a 0,12 junto à boca. A profundidade acompanha temporariamente o grão. A sucção chega a 90 px/s dentro de 17% do comprimento mais o raio do grão, mantendo a tolerância de profundidade e o critério original de ingestão. O clique, a queda, a flutuação, o limite de 60 grãos e o cardume seguem as regras anteriores.

O [teste de alimentação](../tools/alimentacao.py) compara com f40ba86 no Chrome. Cada frequência simulada cobre três posições e três sequências aleatórias, com uma porção de cinco grãos por cenário e até 15 segundos de observação.

| Frequência | Mediana até a primeira mordida antes → agora | Grãos consumidos antes → agora |
|---|---|---|
| 30 Hz | 4,87 → 4,47 s | 42 → 42 de 45 |
| 60 Hz | 4,72 → 3,18 s | 44 → 45 de 45 |
| 120 Hz | 3,17 → 2,31 s | 43 → 45 de 45 |

A contagem usa ingestões efetivas. O teste também verifica reservas exclusivas e elegíveis. O [teste de susto](../tools/susto.py) compara, separadamente, seis segundos após um impacto sem alimento com f40ba86 para cada carpa nas três frequências. As medições descrevem esses cenários e não avaliam a naturalidade visual ou o desempenho gráfico.

### 2.3.4 — Susto durante a alimentação

O motor processa a mordida antes da virada. Em bbc663d, se o grão já estava na boca, a carpa podia engolir e iniciar a fuga no mesmo quadro. O seletor de comida agora consulta a mesma detecção de ameaça da virada antes de reservar o grão. A reserva fica suspensa enquanto a manobra está ativa ou a intensidade de fuga é igual ou superior a 0,4. Depois, a carpa concorre pelos grãos ainda disponíveis.

O [teste conjunto](../tools/reacoes.py) executa no Chrome quatro cenários por carpa a 30, 60 e 120 Hz simulados, com uma carpa isolada por vez. Cada cenário cobre 15 combinações.

- Com o grão na boca e impacto forte, as ingestões no quadro do susto caíram de 15 para zero.
- Com o grão disponível, a reserva voltou entre 1,00 e 1,03 s após o impacto e houve uma ingestão em até 15 s em cada execução. O impacto ocorre no primeiro passo após a reserva inicial.
- Ao retirar o grão durante a fuga, não houve nova reserva nem mordida.
- O cursor rápido próximo foi ignorado a 4,99 s da alimentação e provocou fuga a 5 s. Impactos explícitos continuam válidos durante a proteção.

Em mais três execuções com 13 peixes, uma porção central e um impacto próximo de uma carpa em busca após um segundo, o grupo consumiu cinco grãos por execução em até 15 s, sem reservas duplicadas. O [teste de imersão](../tools/imersao.py) verifica se o clique e o toque enviam uma porção sem enfileirar impacto. Os cenários são determinísticos. Não medem a naturalidade visual nem cobrem todas as posições ou intensidades.

<a id="diagnostico-cardume"></a>

## 2.4-A — Diagnóstico do cardume

O nado coletivo de Shu Ding foi aprovado pelo usuário. Preservamos as regras de separação, alinhamento, coesão, destino e fuga. Dispensamos os refinamentos 2.4-B a 2.4-F. A próxima validação coletiva acompanhará a ampliação.

O [diagnóstico](../tools/cardume.py) usa a população de ce9c170, cinco carpas e oito prateados. No Chrome 159.0.8154.59, executamos três cenários com as sementes 19, 83 e 145, a 60 Hz simulados em 1000 × 700. Cada média cobre os primeiros 30 s, incluindo os 10 s iniciais de nado livre. O estímulo dura uma atualização, 20 px à esquerda do primeiro prateado. O impacto tem força 1,4 e o cursor simulado, velocidade de 1.100 px/s.

| Cenário | Vizinho mais próximo, média | Alinhamento | Sem vizinho | Perto de carpa | Reagrupamento por semente |
|---|---:|---:|---:|---:|---|
| Livre | 28,4 px | 0,945 | 1,74% | 38,93% | Sem estímulo |
| Impacto | 29,2 px | 0,931 | 2,93% | 34,83% | 2,63 / 2,63 / 13,40 s |
| Cursor rápido | 34,1 px | 0,902 | 4,88% | 38,40% | 2,63 / 2,63 / 22,02 s |

O alinhamento é o comprimento médio resultante das direções unitárias do grupo. Vale 1 quando todos apontam na mesma direção. As porcentagens contam observações individuais por quadro. Um prateado está isolado quando não há outro a menos de 90 px. A proximidade de uma carpa usa o limiar de separação do motor, 75% da soma dos comprimentos em projeção. A medida não indica colisão nem considera profundidade.

Nos seis ensaios com estímulo, os oito entraram em fuga no primeiro quadro. Para contar a recuperação, exigimos meio segundo contínuo sem fuga e com os oito ligados por uma cadeia de vizinhos a menos de 90 px. O teste acompanha recuperações pendentes por até 60 s após o estímulo. A semente 145 mostrou uma recomposição mais longa nos dois ensaios. O tempo inclui a reunião do grupo, além do susto. Registrar essa variação para comparação futura.

Na cena imersiva, após 20 quadros de aquecimento, 120 intervalos de requestAnimationFrame em cada janela (1000 × 700 e 390 × 844, DPR 1) tiveram média de 16,67 ms e percentil 95 de 16,80 ms em ambas. A janela em retrato usa Chrome de computador sem interface visível. A cadência mede chamadas do navegador, sem isolar custo da GPU ou prever desempenho com 49 peixes. A simulação com sementes e a medição da cena são independentes.

<a id="blue-tangs"></a>

## 2.4.1 — Blue Tangs e ampliação da população

Plano de 17/12/2026 para a V1, com **8 carpas, 6 Blue Tangs e 35 pequenos prateados**. Os dois primeiros Blue Tangs fazem parte dos seis previstos.

| Cenário de comparação | Carpas | Blue Tangs | Prateados | Total |
| --- | ---: | ---: | ---: | ---: |
| Referência 2.4-A | 5 | 0 | 8 | 13 |
| Primeiro teste com o par | 5 | 2 | 8 | 15 |
| Com as três novas carpas | 8 | 2 | 8 | 18 |
| População da V1 | 8 | 6 | 35 | 49 |

### 2.4.1-A — Primeiro par em cena

A [população](../src/fish/population.mjs) acrescenta tang-01 (52 px, posição 16% × 43%) e tang-02 (58 px, 71% × 68%) depois dos 13 indivíduos existentes. O perfil 2 de Shu Ding já oferece corpo azul, cauda amarela, destinos individuais e fuga. A captura do laboratório mostra o par em lados opostos. Não alteramos o motor nem criamos uma regra de nado em dupla.

Na versão 9c23fa1, o [teste do par](../tools/tangs.py) aplica um impacto ao lado de cada Blue Tang aos 5 s em simulações de 30 s com 15 peixes, semente 19, 1000 × 700, a 30, 60 e 120 Hz. Nos seis ensaios houve deslocamento, fuga imediata, recuperação até o fim e proximidade em projeção com carpas. Essa medida não avalia colisões em profundidade. O teste de população confirmou 15 IDs e 240 valores de desenho em três ciclos com pausa, retomada e redimensionamento. A referência numérica de cinco peixes continua disponível.

Comparação com 2.4-A no Chrome 159.0.8154.59, com o mesmo protocolo de nove simulações. No nado livre, a distância média ao vizinho passou de 28,4 para 30,6 px e o alinhamento de 0,945 para 0,916. Todos os grupos voltaram a se reunir. A recuperação após impacto levou 6,15 / 2,63 / 10,90 s e após cursor rápido 6,13 / 2,63 / 29,23 s. Na primeira sequência, dois prateados reagiram ao impacto e um ao cursor. Nas demais, os oito reagiram. Nas duas janelas a média dos intervalos foi 16,67 ms e o percentil 95 foi 16,80 ms.

O [teste de alimentação](../tools/alimentacao.py) mantém a comparação histórica dos motores com os 13 indivíduos iniciais e mede a população atual separadamente. A comparação histórica falhou ao ser aplicada diretamente aos 15. Com a mesma versão do motor, em até 15 s por cenário a 30, 60 e 120 Hz, o consumo passou de 42/45, 45/45 e 45/45 para 41/45, 40/45 e 45/45. As medianas até a primeira ingestão com o par foram 4,37 / 4,17 / 4,27 s. Somente as carpas reservaram grãos, sem duplicação. A população maior muda também a sequência de sorteios. Não é possível atribuir a diferença somente aos encontros com os Blue Tangs. Acompanhar alimentação e reagrupamento nas próximas comparações.

<a id="populacao-final"></a>

### 2.4.1-B — Oito carpas

A população intermediária chegou a 18. As novas Kohaku koi-06 e koi-08 usam o perfil 1 de 108 e 132 px. A Sanke koi-07 usa o perfil 3 de 120 px. Cada cópia herda a semente visual e os materiais do modelo. O teste de anatomia confirmou larguras de 32,4 px para as Kohaku e 31,752 px para a Sanke. O comparador histórico continua com cinco modelos. A identificação individual entre cópias depende também do tamanho.

### 2.4.1-C — População completa

Acrescentamos quatro Blue Tangs de 48, 55, 50 e 60 px e 27 prateados. Os 35 pequenos usam um único destino coletivo. Apenas as posições e direções de partida foram ajustadas para distribuir o cardume e evitar que uma folha ocultasse um Blue Tang. Os modelos e o motor permanecem intactos. A cena de repouso foi recapturada nas três proporções e no laboratório.

### 2.4.1-D — Validação em 17/12/2026

No Chrome 159.0.8154.59, usando o protocolo da 2.4-A, obtivemos as seguintes referências. Intervalos médios e percentil 95 em ms por janela, DPR 1. As duas primeiras linhas são as medições anteriores. A linha de 18 corresponde à configuração intermediária, antes da redistribuição.

| Peixes | Vizinho em nado livre | Alinhamento | 1000 × 700 média / p95 | 390 × 844 média / p95 |
|---|---:|---:|---:|---:|
| 13 | 28,4 px | 0,945 | 16,67 / 16,80 | 16,67 / 16,80 |
| 15 | 30,6 px | 0,916 | 16,67 / 16,80 | 16,67 / 16,80 |
| 18 | 29,2 px | 0,928 | 16,67 / 16,80 | 16,67 / 16,80 |
| 49 | 18,1 px | 0,877 | 16,67 / 16,90 | 17,78 / 16,90 |

O p95 em retrato abaixo da média indica que alguns intervalos longos elevaram a média. A cadência varia com a carga local. A tela estreita foi simulada no computador.

- Os 35 prateados reagiram em cada ensaio. Recuperação em 3,13 / 2,63 / 4,17 s após impacto e 3,07 / 9,98 / 5,75 s após cursor rápido. A proximidade em projeção aumentou. Alguns prateados quase se tocam na captura em retrato.
- Os seis Blue Tangs nadaram, reagiram e saíram da fuga nos 18 ensaios. As oito carpas passaram nos testes individuais a 30, 60 e 120 Hz. Nenhuma das 24 mordidas simultâneas ao impacto da revisão bbc663d reapareceu.
- Uma composição preliminar deixou dois ensaios coletivos sem consumo após susto. Restauramos a posição da Butterfly e ajustamos a formação inicial dos prateados. Repetindo os três ensaios, foram consumidos 4, 5 e 2 grãos de cinco em 15 s. Sem impacto, nos 27 ensaios a 30, 60 e 120 Hz, o consumo foi 41, 38 e 40 de 45, respectivamente. Total de 119/135 ante 126/135 com 15 peixes. O teste histórico usa a população de cc7884a. A ampliação altera a vizinhança e a sequência aleatória, mesmo com as regras preservadas.
- O teste de população verifica 49 IDs e 784 valores no buffer de desenho em três ciclos com pausa, retomada e redimensionamento. Conferimos capturas em paisagem e retrato. Reavaliar em aparelho móvel real e nos dois temas quando disponíveis.

## 2.5 — Encerramento em 17/12/2026

- **2.5-A.** O [relatório técnico](evidencias/etapa-2.5-a.md) registra testes, desempenho e limitações. A aplicação de e464cd3 permanece a referência. A validação técnica foi publicada em a92750b.
- **2.5-B.** O usuário informou que realizou a validação visual e pediu o encerramento. Confirmou a manutenção do fundo branco liso. Não foram fornecidos vídeos ou resultados individuais da inspeção. Os vídeos previstos ficam como evidência opcional.
- **2.5-C.** Encerramento funcional e documental com oito carpas, seis Blue Tangs e 35 prateados. Preservar os controles e comportamentos atuais. Na próxima validação, acompanhar grãos junto às bordas, desempenho em celular real e memória gráfica. A [Etapa 3](agua-luz-temas.md) está apenas planejada.

### Critérios originalmente previstos

- Reiniciar e conferir contagem, marcas e nadadeiras. Seguir cada carpa durante cruzamentos sem rótulos, inclusive após pausa e redimensionamento.
- Registrar vídeos de reta, curva, repouso, alimentação e recuperação. Repetir uma onda no mesmo ponto, observando distância entre vizinhos, tempo de reagrupamento e indivíduos isolados.
- Comparar as quatro populações da Etapa 2.4.1 no mesmo ambiente. Registrar dimensões, densidade de pixels, sementes, duração, média e percentil 95 dos intervalos entre quadros. Repetir em retrato e reexecutar as regressões da Etapa 1.1.
- Validar a composição de 49 peixes, observando sobreposições, espaço aberto e tempo de reagrupamento. Documentar limitações. A calibração de luz e temas pertence à Etapa 3.
