# Direção artística do Aquário

Em 16/12/2026, foi escolhido um lago ornamental visto de cima, minimalista e naturalista, com carpas e pequenos cardumes. A cena deve convidar tanto à observação quanto à interação.

Na Etapa 2.1, o fundo do lago claro passou a branco puro (#fff), sem textura marfim. A prancha Marfim continua como referência de composição.

## Página editorial e Aquário ativo

Direção definida em 19/12/2026 para a [Etapa 4](interacoes-controles.md#plano). As quatro imagens são estudos gerados com IA. Representam a experiência desejada. A Etapa 4.2 implementou os dois estados de repouso. Ver [capturas reais](interacoes-controles.md#editorial). A [Etapa 4.3.1](interacoes-controles.md#peixes) acrescentou peixes e sombras sobre o texto. A [Etapa 4.3.2](interacoes-controles.md#agua-editorial) acrescentou ondas, cáusticas e reflexos sobre o conteúdo. A refração das letras continua em aberto.

| Estado | Branco monocromático | Jade profundo |
| --- | --- | --- |
| Página em repouso | [![Página branca, marca V, título Aquário e guia de atalhos](conceitos/editorial-branco-repouso.png)](conceitos/editorial-branco-repouso.png) | [![Página jade com texto claro e ícone de sol](conceitos/editorial-jade-repouso.png)](conceitos/editorial-jade-repouso.png) |
| Aquário ativo | [![Carpas sobre o parágrafo e o tutorial sob água incolor](conceitos/editorial-branco-ativo.png)](conceitos/editorial-branco-ativo.png) | [![Mesma composição sob água jade com reflexos e sombras](conceitos/editorial-jade-ativo.png)](conceitos/editorial-jade-ativo.png) |

### Página em repouso

Ao abrir, mostrar apenas a página editorial. Usar a identidade do Design System 3.0 do portfólio Valentim como ponto de partida. À esquerda, alinhar a marca V recortada, um filete vertical de 1 px e uma coluna curta com título, apresentação em primeira pessoa, crédito a Shu Ding, link “Ver projeto” para o case do Aquário e guia de atalhos. Preservar espaço livre à direita. No refinamento de 19/12/2026, usar o V isolado acima do título, Inter 18 px seminegrito no título, Inter 16 px nos parágrafos e IBM Plex Mono nas teclas. No desktop, o guia mostra W e Espaço como teclas com contornos finos e sombra inferior de 2 px. A terceira linha mantém Clique junto a um mouse com o lado esquerdo destacado. As três descrições ficam alinhadas. No modo móvel, o seletor nativo ocupa o lugar da lista. No claro, usar #292929 para título e marca e #494949 para texto. O botão contornado combina o ícone e o nome do tema de destino. Marca, fontes e redação das imagens são aproximações.

No claro, usar fundo branco puro e interface em preto e escala de cinza. No escuro, fundo jade uniforme com texto claro. No alto à direita, mostrar apenas o botão de tema, com lua ou sol e nome acessível. O tutorial faz parte do texto. Sem barra fixa de ações, peixes, folhas, ondas ou sombras em repouso.

### A página como fundo do lago

W ativa a água sobre toda a janela sem deslocar o conteúdo. Do fundo para a superfície, a ordem visual é página editorial, sombras projetadas, peixes e plantas, luz e ondulações. Peixes coloridos podem encobrir palavras momentaneamente, inclusive sobre o título e os atalhos. Evitar zonas de desvio e transparência artificial dos animais sobre a coluna. Manter o HTML selecionável e o link e o tema utilizáveis.

A refração suave das letras é uma intenção artística sujeita à prova de viabilidade. A experiência essencial deve funcionar com texto estável sob a água. As imagens exageram o porte das carpas e as sombras. Preservar os 49 peixes e a calibração da Etapa 3 como referência inicial. Encerrar com W restaura a leitura sem perder tema ou posição. Trocar o tema em repouso mantém a página parada.

## Referências anteriores do lago

As duas imagens foram geradas durante o planejamento para orientar a futura implementação. Elas mostram o mesmo enquadramento e a mesma disposição dos animais para facilitar a comparação de luz e cor. A [captura atual](../assets/populacao.png) registra os 49 peixes no fundo branco.

### Modo claro — Branco liso

A água é cristalina e incolor, sem tonalidade jade. O fundo é branco puro e uniforme (`#FFFFFF`), sem grão, manchas, gradiente ou textura mineral. A prancha Marfim abaixo orienta apenas a composição. Sombras suaves separam as nadadeiras brancas do fundo. O verde fica restrito à vegetação.

![Cinco carpas e um pequeno cardume vistos de cima sobre fundo marfim, com ondas circulares no centro e folhas nos cantos opostos.](conceitos/marfim-claro.png)

### Modo escuro — Jade profundo

O jade profundo ocupa toda a água, com margens mais escuras e luz difusa no centro. Reflexos finos desenham as ondulações. Preservar a leitura do cardume prateado e os detalhes das escamas claras e douradas.

![As mesmas carpas e o cardume sobre jade profundo, com sombras densas e linhas de luz esverdeadas nas ondulações.](conceitos/jade-profundo.png)

Na troca de tema, preservar a posição e o movimento de cada animal enquanto mudam a luz e as cores do ambiente.

## Composição

Usar as carpas como primeiro ponto de atenção. Acompanhar uma delas com o olhar deve ser fácil mesmo quando o cardume atravessar a cena. Reservar uma faixa diagonal de água aberta entre dois agrupamentos assimétricos de folhas nas margens. O espaço livre permite ver as ondas se dissiparem. Evitar manter os peixes presos a posições de composição.

Em telas estreitas, reduzir primeiro a vegetação lateral e a densidade de detalhes do fundo. Conferir se uma carpa consegue completar uma curva visível e se o cardume ainda parece um grupo. Manter controles fora da trajetória visual central.

## Cor, matéria e luz

| Elemento | Cor inicial | Aplicação |
| --- | --- | --- |
| Fundo no modo claro | `#FFFFFF` | Branco liso sob água incolor |
| Água no modo escuro | `#042922` a `#10574D` | Jade profundo das margens ao centro |
| Folhas | `#476B50` | Verde fosco com nervuras discretas |
| Carpas | `#C8442E` e `#FFFCF3` | Vermelhão e branco perolado, com manchas de escalas diferentes |
| Cardume | `#536C73` | Dorso cinza azulado e lampejos prateados durante as curvas |

As cores são amostras de direção, sem medição do vídeo. A iluminação altera o resultado percebido. Usar uma fonte lateral suave. Separar a carpa branca do fundo pela sombra e pelo volume dos flancos. Preservar detalhe nas escamas claras quando uma linha de luz cruzar o animal.

## Ritmo e interação

Alternar impulsos curtos e deslizamentos longos nas carpas. Dar ao cardume mudanças de direção mais rápidas e intervalos de calma. Reservar ondulações marcantes para o toque e a alimentação. A tecla A agita a água. Com movimento reduzido, apresentar uma composição estática legível e oferecer ativação explícita.

## Comparações para a futura prova

1. Comparar os dois modos com a mesma cena. Conferir a neutralidade da água no claro, a visibilidade do cardume no escuro e a continuidade do nado durante a troca.
2. Comparar carpas sozinhas e com um pequeno cardume. Verificar se o grupo cria movimento secundário sem encobrir a carpa principal.
3. Comparar repouso, toque e retorno à calma. Conferir a relação entre onda, luz e sombra na mesma região.
4. Repetir em paisagem e retrato. Guardar capturas, parâmetros, ambiente e limitações conforme o [plano de evidências](projeto.md).

A [primeira versão](requisitos.md) prevê 8 carpas, 6 Blue Tangs e 35 pequenos prateados nos dois modos. As carpas permanecem em primeiro plano. O azul e o amarelo dos Blue Tangs criam pontos de contraste, e os prateados dão movimento ao conjunto. A mistura de espécies é uma escolha ornamental. A prancha clara orienta a composição e a escura orienta a luz e a cor do jade. A contagem segue o [plano da Etapa 2.4.1](carpas-e-cardumes.md#blue-tangs).
