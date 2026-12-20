# Etapa 4 — Interações e controles

## 4.1 — Diagnóstico de 19/12/2026

Revisão `3cd72be`, Chrome 159.0.8154.110 no Windows, com mouse, teclado e toque emulado. Nenhuma alteração na aplicação ou no motor. Os requisitos RF e RA citados estão em [requisitos](requisitos.md).

### Controles disponíveis

| Entrada | Resultado atual |
| --- | --- |
| W | Inicia a cena estática ou encerra a ativa, inclusive durante a pausa. |
| Espaço | Pausa ou retoma a cena pronta. |
| Enter | Solta cinco grãos no centro durante o nado. |
| A | Agita a água no centro durante o nado. |
| T ou controle do tema | Alterna entre Branco liso e Jade profundo, inclusive em repouso e pausa. |
| Clique ou toque no lago ativo | Solta uma porção no ponto escolhido. Em tela de toque, o primeiro toque em repouso inicia sem alimentar. |
| Movimento e arraste | Produzem rastros. A distância ao ponto inicial determina se o clique ainda pode alimentar. |
| Rodapé em tela de toque | Inicia, encerra, pausa, retoma e troca o tema. |

Quando o foco está no controle de tema, Enter e Espaço ativam esse controle. O tratamento em [main.mjs](../src/main.mjs) preserva essa convenção do teclado. Os atalhos também são escutados dentro do documento do lago. A cena começa estática e a pausa manual é distinta da suspensão por aba oculta.

### Evidências e pendências

1. **Clique sob as instruções (RF-05).** Em 1000 × 700, iniciar com W e clicar no texto “Espaço · pausar”. A cena seguiu em execução e o motor recebeu cinco grãos em (373, 662). O CSS deixa o clique atravessar os textos de iniciar, encerrar, pausar e alimentar no desktop. Apenas o tema recebe o clique diretamente. Verificar que uma ação no rodapé jamais alimente por engano.
2. **Bordas (RF-06).** Em 1000 × 700, a 5 px de cada margem, 12 ensaios com sementes 19, 83 e 145 deram 43 ingestões e 17 saídas em 60 grãos. Na referência, 132 de 135 foram ingeridos e três expiraram. Em uma repetição instrumentada, contamos os centros fora do retângulo logo após distribuir a comida, antes da primeira atualização. Foram 21 de 60 nas bordas e zero de 135 na referência. A contagem inicial e as saídas finais medem momentos diferentes. O motor espalha grãos num raio de até 28 px com velocidade inicial para fora do centro da porção. Só remove por posição além da margem de 20 px. Avaliar a distribuição antes de cogitar mudanças nas carpas. O limite de 60 partículas foi respeitado.
3. **Clique e arraste.** Partindo de (100, 100), mover o mouse 10 px e soltar gerou uma porção. Com 11 px não houve alimentação. Um evento sintético de cancelamento antes de soltar também impediu a porção. O clique mantido por 700 ms produziu uma única porção. O limite atual é estritamente maior que 10 px, conforme o código. Falta conferir movimentos involuntários e cancelamentos reais em celular.
4. **Reinício (RF-09).** Em Jade, pausar e usar W duas vezes preservou o tema e iniciou a nova cena em execução. Encerrar limpa a pausa por definição em [scene.mjs](../src/scene.mjs). Falta uma ação de reinício que preserve a pausa manual. R é uma proposta. H para ocultar instruções é opcional.
5. **Foco e alvos (RA-01 a RA-07).** Somente o tema entra na ordem de Tab entre os controles do rodapé. Início e pausa usam textos sem foco nativo. Em 390 × 700 com toque emulado, “pausar” mediu 41 × 44 e “Claro” 35 × 44 pixels CSS, abaixo dos 44 × 44 definidos no projeto. “Encerrar” mediu 55 × 44 e “Jade profundo” 90 × 44. Falta confrontar o botão de alimentação previsto em RF-06 com a interface imersiva e garantir acesso por teclado e toque às ações de alimentar e agitar. Verificar leitor de tela, contraste sobre ondas, zoom de 200% e navegação em aparelho físico.

### Reprodução e limites

Com o [servidor local](../README.md) na porta 8765, executar `python tools/imersao.py` e `python tools/destino_alimento.py`. Passaram as duas entradas com mouse e toque emulado, incluindo redimensionamento, pausa e troca de tema. O segundo script acompanha os grãos até consumo, expiração ou saída. Os testes adicionais de foco, tamanho, cancelamento, clique sob o rodapé e contagem inicial foram sondagens temporárias no navegador. Para repetir, medir os elementos com `getBoundingClientRect()`, consultar `document.elementFromPoint` e observar as chamadas a `D.feed` como em imersao.py. Para a contagem inicial, inspecionar `pond.pellets` logo após `pond.feed` no ensaio de destino.

<a id="plano"></a>
## Planejamento revisado em 19/12/2026

A [composição editorial](direcao-artistica.md#página-editorial-e-aquário-ativo) substitui a proposta de manter as instruções no rodapé. O diagnóstico acima descreve a versão existente. A página em repouso foi implementada em 4.2. A sobreposição começou em 4.3.1. A iluminação da superfície entrou em 4.3.2. A captura foi testada isoladamente em 4.3.3-B. A integração entrou em 4.3.3-C. A avaliação em 4.3.3-D manteve os valores aprovados.

<a id="editorial"></a>
### 4.2 — Composição editorial e identidade visual

Implementada em 19/12/2026. A marca, apresentação, link local e guia em HTML permanecem legíveis sem WebGL2. A lua ou o sol é o único botão. T troca o tema sem iniciar o motor. Em telas estreitas, a marca fica acima do texto e o filete passa à horizontal.

| Capturas reais | Branco | Jade |
| --- | --- | --- |
| 1774 × 887 | [Desktop](evidencias/editorial/claro-1774.png) | [Desktop](evidencias/editorial/jade-1774.png) |
| 390 × 844 | [Retrato](evidencias/editorial/claro-390.png) | [Retrato](evidencias/editorial/jade-390.png) |

Em Chrome, `python tools/editorial.py` verificou os dois temas em 1774, 1000, 390 e 320 px de largura, fontes locais, ausência de rolagem horizontal e de carregamento do lago em repouso. Na revisão 8f13a74, W ocultava o artigo. A 4.3.1 substituiu esse comportamento. Ao encerrar, a posição de leitura é mantida. Passaram imersão, troca entre abas reais e validação de temas, inclusive a alternativa editorial sem WebGL2. O teste de imersão usa W e Espaço também na emulação de toque. O antigo rodapé foi removido. O acesso ao lago sem teclado ainda precisa de definição na 4.5.

<a id="refinamento"></a>
#### Refinamento editorial de 19/12/2026

O V isolado aparece acima do título. O botão indica o tema de destino. Os dois parágrafos permanecem integrais. O guia apresenta W, Espaço e Clique em linhas sucessivas. A, T, Enter e arraste continuam disponíveis. O teste editorial verifica o alinhamento vertical em seis larguras nos dois temas. O conteúdo termina em 402 px na janela de 1436 × 830 e 435 px na de 1920 × 911.

| Tema | Desktop | Desktop amplo | Retrato |
| --- | --- | --- | --- |
| Branco | [1436](evidencias/refinamento-editorial/claro-1436.png) | [1920](evidencias/refinamento-editorial/claro-1920.png) | [390](evidencias/refinamento-editorial/claro-390.png) |
| Jade | [1436](evidencias/refinamento-editorial/jade-1436.png) | [1920](evidencias/refinamento-editorial/jade-1920.png) | [390](evidencias/refinamento-editorial/jade-390.png) |

### 4.3 — Sobreposição do Aquário

<a id="peixes"></a>
#### 4.3.1 — Peixes e sombras sobre o conteúdo

Implementada localmente em 19/12/2026. Compare o mesmo instante em [Branco liso](evidencias/sobreposicao/claro.png) e [Jade profundo](evidencias/sobreposicao/jade.png). A página fornece o fundo. O [programa gráfico editorial](../src/water/editorial.glsl) desenha os animais, plantas e grãos e usa a sombra calculada pelo motor para escurecer o que está abaixo. A intensidade é menor no branco. A água continua simulada internamente. Na revisão c2666ee, a superfície visível permanece uniforme fora dos objetos e sombras. O laboratório mantém a composição anterior.

O navegador entrega cliques e seleção ao HTML. A janela repassa ao motor o movimento do ponteiro e alimenta somente fora do cabeçalho, guia, marca, link, avisos e botão. Encerrar remove os ouvintes dessa execução. O botão fica acima da camada gráfica. Ao trocar o tema, a cena redesenha o último quadro com tempo zero para evitar cores antigas se a pausa chegar imediatamente.

No Chrome local, `python tools/sobreposicao.py` verificou a posição do cabeçalho, visibilidade do texto e dos animais, seleção real por arraste, coordenadas do ponteiro, acionamento do link com navegação interceptada e alimentação em área livre. Também alternou e pausou no mesmo turno. A comparação usa a mediana da diferença de pixels e a preservação dos glifos, pois a área das sombras varia com o nado. A inspeção visual das capturas complementa a medição.

Passaram os testes de página editorial, imersão com mouse e toque emulado, temas, indisponibilidade de WebGL2 e suspensão por aba. O ensaio de ondas compara o desenho dos peixes e dos grãos com 8f13a74 nos quadros 24, 48, 75 e 240 de duas resoluções, incluindo alimento, impacto e quatro trocas. A avaliação em celular físico permanece pendente.

<a id="agua-editorial"></a>
#### 4.3.2 — Água e iluminação sobre a página

Implementada localmente em 19/12/2026. Capturas reais de 1000 × 700 no Chrome, com semente 19 e relógio controlado. Cada linha mostra o mesmo quadro nos dois temas.

| Cena | Branco liso | Jade profundo |
| --- | --- | --- |
| Quadro 24, sem gesto | [Calma](evidencias/agua-editorial/claro-calma.png) | [Calma](evidencias/agua-editorial/jade-calma.png) |
| Quadro 56, após A e movimento sobre o texto | [Onda](evidencias/agua-editorial/claro-onda.png) | [Onda](evidencias/agua-editorial/jade-onda.png) |

A [composição editorial](../src/water/editorial.glsl) reaproveita a inclinação da superfície, a concentração de luz e os reflexos calculados pelo motor. No branco, a face menos iluminada dá contraste à crista sem tingir o fundo. No Jade, o CSS mantém a luz central atrás do HTML enquanto o lago está ativo. A camada WebGL acrescenta luz esverdeada e penumbra. O brilho diminui sobre os peixes e as folhas. O texto mantém posição e seleção, sem captura nem distorção.

- `python tools/agua_editorial.py` repete o ensaio sem animais, plantas ou bolhas. Entre os quadros 24 e 56, a cor mudou mais de dois níveis em pelo menos um canal em 45,1% dos pixels de letras selecionados no claro e 85,6% no Jade. A seleção usa o canal vermelho da página sem água na região de x 160–619 e y 80–509, abaixo de 60 no claro e acima de 200 no Jade. Isso mede a incidência da luz, sem certificar contraste ou leitura.
- `python tools/sobreposicao.py` passou a verificar variação de fundo na coluna e na área livre em vez de exigir fundo quase imóvel. Mantém as verificações de glifos, pausa, retorno, seleção, link, alimentação e tema.
- `python tools/ondas.py` comparou c2666ee em tema fixo com a versão atual sob quatro trocas, com alimento e impacto em ambas. Os dados de desenho dos 49 peixes e dos grãos coincidiram nos quadros 24, 48, 75 e 240 em 1000 × 600 e 390 × 844. O teste de imersão passou com mouse e toque emulado nas duas páginas. Também passaram página editorial, temas, abas e reprodução do gerador. Desempenho em celular físico segue pendente.

#### Próximas etapas

- **4.3.3 — Estudo da refração.** Avaliar captura do HTML, suporte, alinhamento, custo e seleção de texto. HTML-in-Canvas continua experimental. Garantir sobreposição com HTML estável quando a refração estiver indisponível.

### 4.3.3-E — Compatibilidade e desempenho

[Validação nos três navegadores](validacao-refracao.md) com correção do encerramento voluntário no Firefox. A captura e o Overlay mantêm os valores aprovados na etapa D.

<a id="controles"></a>
### 4.4 — Atalhos, gestos e alimentação

Implementada em 20/12/2026. W inicia ou encerra. R recria a cena ativa com os mesmos 49 identificadores, sem comida residual, mantendo tema e pausa manual. Encerrar com W limpa a pausa. Espaço pausa ou retoma, A agita, Enter alimenta no centro e T alterna o tema. Enter no link e Enter ou Espaço no botão conservam a ação nativa. O guia mantém W, Espaço e Clique. H não foi adotado.

Um clique ou toque primário em área livre entrega cinco grãos. Deslocamento acima de 10 px cancela a porção mesmo retornando à origem. A seleção, os controles, os modificadores, a rolagem, a perda de foco, o cancelamento do ponteiro e a mudança de estado da cena invalidam o gesto de alimentar. O movimento continua chegando à água sobre o conteúdo.

A porção mantém o disco de 28 px e reserva 5 px para o tamanho dos grãos. O centro é ajustado apenas perto dos limites, com redução do disco em dimensões inferiores a 66 px. Após as correntes e colisões, cada grão que alcança a margem fica dentro dela e retorna com metade da velocidade no eixo afetado. Permanecem o limite de 60 partículas e a expiração original.

**Resultados no Chrome 159** com `python tools/destino_alimento.py`, 1000 × 700, sementes 19, 83 e 145, até 45 s por ensaio. A referência e os cantos usam 30, 60 e 120 atualizações por segundo. As bordas a 5 px usam 60. A referência anterior é d2e8c97.

| Amostra | Grãos | Ingeridos | Expirados | Saídas |
| --- | ---: | ---: | ---: | ---: |
| Referência interna antes e depois | 135 | 132 | 3 | 0 |
| Bordas antes | 60 | 43 | 0 | 17 |
| Bordas depois | 60 | 59 | 1 | 0 |
| Cantos depois | 180 | 177 | 3 | 0 |
| Duas porções depois | 30 | 30 | 0 | 0 |
| 14 porções depois, após aplicar o limite | 180 | 175 | 5 | 0 |

`python tools/controles.py` verificou os dois caminhos, toque emulado, limite de arraste, cancelamento, pausa, reinício e uma única porção após reiniciar. Também passaram `imersao.py`, `refracao.py`, `reacoes.py`, `sobreposicao.py`, `validar_temas.py` e `python -O tools/adaptar.py --check`. O teste de alimentação acompanha as posições na criação e após cada atualização. As medições são simulações locais. Celular físico permanece pendente.

<a id="acessibilidade"></a>
### 4.5 — Responsividade e acessibilidade

Implementada em 20/12/2026. A seção Interações mostra W e Espaço como teclas e Clique com o ícone de mouse decorativo no desktop. [Ver projeto](http://127.0.0.1:4173/projetos/aquario/) abre o case local em nova aba nos dois temas. O teste editorial verifica a URL, a permanência da página original e o isolamento da nova aba com `noopener`. Apenas com `max-width: 1024px`, `pointer: coarse` e `any-hover: none` juntos, a seção apresenta um seletor HTML de ações e uma orientação conforme o estado da cena. A escolha executa a ação e volta ao título do seletor. São oferecidos início, pausa, retomada, alimentação no centro, agitação, reinício e encerramento. A pausa desativa alimentar e agitar. Os atalhos não interceptam o teclado dentro do seletor. O tema continua sendo o único botão.

A região principal usa o título e a descrição do lago. Os demais atalhos têm texto para leitura assistiva. O estado textual só é atualizado quando muda, sem narrar quadros ou grãos. Foco com contorno e fundo, bordas mais contrastantes e alvos de pelo menos 44 px no toque. A ativação continua explícita para todos, inclusive com movimento reduzido. O leitor pode encerrar a cena para ler o artigo sem movimento.

[Desktop branco](evidencias/acessibilidade/claro-desktop.png) · [Desktop Jade](evidencias/acessibilidade/jade-desktop.png) · [Detalhe branco](evidencias/acessibilidade/claro-lista.png) · [Detalhe Jade](evidencias/acessibilidade/jade-lista.png)

| Tema | Toque emulado, 390 × 844 | Reinício em pausa | Zoom do navegador em 200% |
| --- | --- | --- | --- |
| Branco | [Repouso](evidencias/acessibilidade/claro-toque.png) | [Pausa](evidencias/acessibilidade/claro-pausa.png) | [Zoom](evidencias/acessibilidade/claro-zoom.png) |
| Jade | [Repouso](evidencias/acessibilidade/jade-toque.png) | [Pausa](evidencias/acessibilidade/jade-pausa.png) | [Zoom](evidencias/acessibilidade/jade-zoom.png) |

**Validação local** com `python tools/acessibilidade.py` no Chrome 159.0.8154.110 em Windows.

- Nos dois temas, sem rolagem horizontal em larguras de 320, 360, 390, 640, 768, 844, 1024, 1025 e 1436 px. Emulação de toque exibiu o seletor até 1024 px e a lista acima disso. O mouse manteve a lista em todas as larguras. A regra usa características informadas pelo navegador e não identifica modelos físicos. A lista termina em 413 px na janela de 1436 × 830 e 446 px em 1920 × 911. Repetição com fonte raiz em 200% em 320, 390 e 640 px. Perfil temporário com zoom real de 200% no endereço local e área útil de 632 × 352 px, início, troca de tema e encerramento.
- Tab, foco visível, Enter e Espaço no botão de tema, árvore de acessibilidade e abertura estática com preferência de movimento reduzido. Mínimos medidos em repouso para texto e bordas de controles foram 7,46:1 e 3,54:1 no branco, 9,72:1 e 4,40:1 no Jade.
- Seleção de opções pelo Playwright e rolagem com eventos de toque emulados na captura e no Overlay. Regressões de página editorial, imersão, controles, refração e temas passaram, incluindo a página estática sem WebGL2.
- Ainda faltam a experiência do seletor nativo em celular real, Safari e leitura com tecnologia assistiva. A inspeção da árvore não valida a narração. A passagem de peixes e de ondas pode ocultar trechos durante a animação. Os valores de contraste medidos não garantem contraste em cada quadro.

### 4.6 — Validação conjunta

[Relatório da Etapa 4.6](validacao-conjunta.md) com oito capturas, comparação com as pranchas, regressões, intervalos de desenho e limitações. Os dois temas usam o V como ícone de aba e o botão mostra “Escuro” ou “Claro” conforme o destino. O fluxo com os dois servidores locais verifica também a abertura real do case sem perder a sessão do Aquário.

<a id="captura-html"></a>
### 4.3.3-B — Prova isolada de HTML-in-Canvas

Em 19/12/2026, com o servidor local na porta 8765, rodamos `python tools/captura_html.py` no Chrome 159.0.8154.110, 1436 × 830, DPR 1. O teste abre cada página em repouso e importa o motor original de Shu Ding no documento principal da aba de teste. A cena Overlay do produto fica intacta. Sem suporte à API, o teste termina indicando que a captura não foi validada.

1. Confirmamos que o elemento enviado a `texElementSubImage2D` continha o artigo e que o canvas WebGL2 continha o HTML real.
2. Logo, título, parágrafos, link e comandos mantiveram a geometria. O botão absoluto desceu de 30 para 60 px. Aplicar `display: flow-root` ao main apenas no teste conteve a margem do artigo e recuperou todas as medidas originais.
3. Uma onda em (340, 165) distorceu as letras nos dois temas. Há separação visível de cores. As capturas mostram os peixes e o acabamento do motor original. O instante da onda e as posições variam entre execuções.
4. O arraste selecionou texto do primeiro parágrafo. A consulta ao WebGL retornou zero erros. Ao encerrar, aguardamos a restauração do DOM e confirmamos geometria, remoção do canvas e funcionamento do botão de tema.

[Claro antes](evidencias/captura-html/claro-antes.png) · [Claro com onda](evidencias/captura-html/claro-onda.png) · [Jade antes](evidencias/captura-html/jade-antes.png) · [Jade com onda](evidencias/captura-html/jade-onda.png)

O teste separado `python tools/sobreposicao.py` passou nos dois temas. Permanecem em aberto a integração com os 49 peixes, a precisão do clique durante a distorção, outros navegadores, telas menores e custo de renderização.

<a id="refracao"></a>
### 4.3.3-C — Refração integrada em 20/12/2026

W carrega o motor adaptado sob demanda. Em navegadores compatíveis, o artigo real passa para o canvas do documento principal. A textura da página usa os deslocamentos de cor do motor de Shu Ding sob a composição editorial existente. O primeiro quadro confirma a inicialização. O botão mantém a posição com `flow-root`. O ponteiro chega diretamente ao motor e a página continua responsável pelos atalhos e pelo clique para alimentar.

T ou o botão atualiza o fundo, as letras e os programas gráficos sem recriar o lago. Na pausa, um novo desenho usa os dados congelados. W restaura o HTML. A ausência da API, um erro de captura ou 12 segundos sem primeiro quadro levam ao Overlay em iframe. Também é possível usar `?modo=overlay`. A recuperação após falha recria os peixes e a água, preservando tema e pausa. Sem WebGL2 permanece o artigo estático.

**Evidências no Chrome 159.0.8154.110** — [Branco](evidencias/refracao/claro.png) e [Jade](evidencias/refracao/jade.png), 1436 × 830, mesmo quadro pausado após movimento rápido. As franjas coloridas podem encobrir palavras. A intensidade original permanece sem calibração.

- `python tools/refracao.py` passou nas duas entradas. Foram observados 49 identificadores únicos, seleção de texto, uma porção de cinco grãos, troca de tema na pausa sem mudança de posições ou tempo, retomada, encerramento e reinício. O Overlay funcionou sem API, com exceção no envio da textura e com falha durante a pausa.
- Passaram `editorial.py`, `abas.py --temas` e `validar_temas.py`, incluindo o caminho estático sem WebGL2. Os testes dependentes do iframe usam explicitamente o Overlay. Passaram também `sobreposicao.py`, `imersao.py`, `cardume.py` e `agua_editorial.py`. Este último passou a localizar os glifos pela cor atual do parágrafo, pois o limite anterior excluía o cinza editorial. A média sobre glifos com ondas foi 95,8 no branco e 186,7 no Jade, na escala de 0 a 255.
- `python -O tools/adaptar.py --check` confirmou a reprodução do motor adaptado. Outros navegadores, aparelhos físicos e custo da captura continuam sem validação nesta etapa.

<a id="calibracao"></a>
### 4.3.3-D — Avaliação visual em 20/12/2026

Após aprovação visual do usuário, mantivemos os parâmetros de 836d698. No Chrome local a 1436 × 830, comparamos dois quadros pausados, um de água calma e outro após mover o ponteiro de (450, 160) a (230, 160). Em cada quadro, o teste alternou os temas e verificou a igualdade dos dados de desenho dos peixes. A variante temporária aplicada em memória reduziu em 20% o deslocamento da página e pela metade a dispersão relativa, sem alterar a simulação.

| Cena | Atual | Variante suave |
| --- | --- | --- |
| calma · claro | [Atual](evidencias/calibracao/calma-claro-atual.png) | [Suave](evidencias/calibracao/calma-claro-suave.png) |
| calma · jade | [Atual](evidencias/calibracao/calma-jade-atual.png) | [Suave](evidencias/calibracao/calma-jade-suave.png) |
| onda · claro | [Atual](evidencias/calibracao/onda-claro-atual.png) | [Suave](evidencias/calibracao/onda-claro-suave.png) |
| onda · jade | [Atual](evidencias/calibracao/onda-jade-atual.png) | [Suave](evidencias/calibracao/onda-jade-suave.png) |

A água calma manteve a leitura nos dois temas. Na onda forte, as franjas coloridas diminuíram, mas as palavras sob a crista continuaram difíceis de ler nas duas versões. O ganho observado não justificou alterar o efeito aprovado. A conclusão é visual e limitada a essas amostras.
