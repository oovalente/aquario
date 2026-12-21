# Aquário — construção, arquitetura e base para o case

> Documento trazido do planejamento no portfólio em 16/12/2026. Este repositório independente passa a ser sua fonte principal. Menções ao gerador, aos templates e às rotas do portfólio descrevem a integração de origem, não arquivos já existentes aqui. Leia [Integração com o portfólio](integracao-portfolio.md) e [Continuidade](continuidade.md).


Etapa 2 encerrada em 17/12/2026. A [Etapa 3](agua-luz-temas.md) avançou até a [validação local de 3.5](evidencias/etapa-3-5/README.md). As duas páginas permitem trocar o tema na mesma cena. A [Etapa 4.1](interacoes-controles.md) registrou o diagnóstico das interações, sem alterar os controles.

Leia primeiro [Requisitos](requisitos.md) para entender os objetivos e critérios de aceitação. Este documento explica como construir a experiência e como registrar o trabalho para, ao final, escrever sua página no portfólio.

## 1. Ideia central e pergunta do projeto

Transformar uma área do navegador em um ambiente aquático visto de cima, no qual o movimento dos peixes e a resposta da água produzam sensação de vida e profundidade.

**Pergunta central:** como combinar comportamento, deformação do corpo, água e iluminação em uma experiência convincente, mantendo interação acessível e custo adequado ao navegador?

O projeto é um estudo de computação gráfica aplicado à web. A interface deve ser simples: observar, alimentar, agitar a água, pausar e reiniciar. Complexidade de shaders e parâmetros fica na documentação e nas ferramentas de desenvolvimento.

## 2. O que aprendemos com a referência

A referência fornecida é o vídeo `2026-12-15_16-12-18.mp4`, do site de [Shu Ding](https://shud.in/). A análise visual mostrou peixes vistos de cima, sombras deslocadas, folhas nas bordas e ondulações que deformam a página. A revisão do [repositório](https://github.com/shuding/shud.in) localizou o motor, a integração e uma explicação técnica.

| Fonte | O que sabemos | Como ajuda |
| --- | --- | --- |
| Vídeo, aproximadamente 0–5 s | Água, peixes e luz compõem uma cena contínua. | Referência de composição e intensidade visual. |
| Vídeo, aproximadamente 10–12 s | Ondulações também deformam o texto. | Diferencia ambiente aquático de refração de conteúdo HTML. |
| Vídeo, aproximadamente 21 s | A página aparece sem o efeito. | Referência para ativação e retorno ao conteúdo normal. |
| `lib/underwater/underwater.js` | Há um motor JavaScript com shaders e simulação. | Base autorizada para estudo e integração. |
| `components/underwater.tsx` e `water-runner.tsx` | O site carrega o motor sob demanda e controla seu ciclo de vida. | Exemplo de integração; React não precisa ser adotado pelo portfólio. |
| `lib/underwater/underwater.d.ts` | Existe uma interface de configuração e controle. | Delimita o que podemos ajustar sem alterar o motor. |
| `app/thoughts/_articles/water.mdx` | Texto técnico marcado como rascunho descreve superfície, luz e peixes. | Material de estudo, com afirmações do autor a verificar no nosso ambiente. |

O usuário confirmou autorização para reutilização em 16/12/2026. Registrar origem e autoria ao incorporar o código. Não apresentar o motor original como criação nossa.

As [medições locais](evidencias/etapa-01.md) referem-se à prova isolada.

## 3. Vocabulário para entender a construção

| Termo | Significado no projeto |
| --- | --- |
| Simulação | Atualização do mundo: posição, velocidade, comportamento, comida e água. |
| Renderização | Transformação desse estado em uma imagem visível. |
| CPU | Executa a lógica geral e prepara dados para a placa gráfica. |
| GPU | Calcula muitas operações gráficas em paralelo. |
| WebGL2 | Interface do navegador para programar a GPU e desenhar no canvas. |
| Shader | Programa que calcula posições ou aparência na GPU, normalmente escrito em GLSL. |
| Malha | Conjunto de vértices e triângulos que forma o corpo do peixe. |
| Textura | Grade de dados lida pela GPU; pode guardar uma imagem, altura da água ou luz. |
| Framebuffer | Destino intermediário onde a GPU desenha antes da imagem final. |
| Cáusticas | Manchas e linhas de luz concentradas pela refração na superfície da água. |
| Refração | Mudança de direção da luz ao atravessar a água; produz distorções aparentes. |
| DPR | Relação entre pixels físicos e pixels CSS. Aumentá-lo melhora detalhe e eleva o custo. |
| HTML-in-Canvas | Recurso de integração entre conteúdo HTML e canvas; disponibilidade deve ser detectada. |

## 4. Base tecnológica e ferramentas

| Ferramenta ou recurso | Papel | Decisão nesta etapa |
| --- | --- | --- |
| HTML e CSS existentes | Estrutura, instruções e controles acessíveis | Manter. |
| JavaScript em módulos | Integração, estado e eventos | Manter o padrão do repositório. |
| WebGL2 e GLSL | Água, peixes, luz e composição | Base gráfica proposta. |
| Motor `underwater` da referência | Ponto de partida para a prova técnica | Reaproveitamento autorizado; extensão a avaliar. |
| Servidor HTTP estático disponível localmente | Servir a prova independente | Confirmar a ferramenta no ambiente. O gerador Python pertence ao portfólio. |
| Git e ferramentas do navegador | Histórico, depuração e perfil de desempenho | Usar desde a prova inicial. |
| Editor de código atual | Leitura e adaptação do motor | Suficiente para começar. |
| Inkscape/Figma | Estudos de composição e diagramas | Opcionais; não são dependências de execução. |
| Blender/Aseprite | Arte 3D ou sprites | Adiar: a proposta inicial usa geometria e aparência procedural. |
| Ferramenta de inspeção de chamadas WebGL | Diagnóstico de passes e recursos | Adotar se o perfil indicar necessidade. |

Não é necessário migrar o site para React, Next.js, Unity ou Godot. Também não é necessário adicionar Three.js para iniciar a integração do motor existente. Se uma ferramenta de build se tornar útil para shaders ou depuração, registrar o motivo; a saída publicada deve continuar sendo estática.

## 5. Arquitetura proposta

Há duas partes: a aplicação do portfólio, que controla a experiência, e o motor gráfico, que executa simulação e desenho.

```text
Página HTML gerada + instruções + controles
                    |
                    v
Controlador da experiência
  estado, preferências, visibilidade e mensagens
                    |
                    v
Adaptador do motor
  carregar, traduzir opções, iniciar e encerrar
                    |
                    v
Motor gráfico de referência / extensões próprias
  comportamento -> peixes e comida
  superfície    -> ondas e perturbações
  renderização  -> luz, sombras e imagem final
                    |
                    v
Canvas WebGL2
```

Eventos de interface chegam ao controlador, que verifica o estado e encaminha ações ao adaptador. O motor retorna disponibilidade ou falhas; a página apresenta mensagens sem expor detalhes técnicos desnecessários.

Essa separação concentra a dependência externa em um ponto e permite explicar quais partes são do autor, quais foram adaptadas e quais foram desenvolvidas neste projeto.

### 5.1 Organização prevista dos arquivos

Os caminhos abaixo são uma proposta; não representam arquivos já implementados.

```text
src/
  main.mjs                  inicialização da experiência
  controller.mjs            estado, pausa e ciclo de vida
  engine-adapter.mjs        interface com o motor de referência
  config.mjs                parâmetros e limites de qualidade
  shaders/                  apenas se forem criados shaders próprios
vendor/underwater/original/underwater.js  distribuição intacta
vendor/underwater/ORIGIN.md               origem, revisão e modificações
styles/aquarium.css         layout da cena e dos controles
index.html                  página independente
assets/                     imagem alternativa e recursos de execução
docs/
  requisitos.md
  projeto.md
  evidencias/               material de processo, quando produzido
```

Arquivos de runtime ficam separados de vídeos, medições e referências de pesquisa. Não criar módulos vazios apenas para reproduzir uma estrutura idealizada; extrair responsabilidades conforme a implementação exigir.

### 5.2 Limites conhecidos da API da referência

A [declaração consultada](https://github.com/shuding/shud.in/blob/main/lib/underwater/underwater.d.ts) expõe `start(options)`, `stop()`, configuração de parâmetros e `splash(x, y, strength)`. Também permite escolher modo de captura ou sobreposição, quantidade de peixes, bolhas, plantas, interatividade e DPR máximo.

Ela não declara operações específicas de pausa, passo de simulação, alimentação por botão ou montagem em um contêiner arbitrário. Portanto, esses pontos precisam ser inspecionados no motor; não podemos presumir que basta chamar uma função pública existente.

O arquivo disponível é uma distribuição compactada com trechos de shaders legíveis. Se não houver uma fonte mais adequada, preservar uma cópia de referência e manter alterações rastreáveis. Evitar editar o arquivo de forma indiscriminada antes de compreender seus estados e recursos.

O primeiro estudo deve responder:

1. O motor funciona nos navegadores e dispositivos disponíveis?
2. O modo de sobreposição pode ser limitado à cena do Lab?
3. Como pausar realmente simulação e efeitos, preservando o estado?
4. Como oferecer alimentação e perturbação por controles HTML?
5. Como o encerramento libera eventos, canvas e recursos da GPU?

Se o motor exigir controle de todo o documento, comparar uma adaptação para contêiner com um documento isolado em iframe de mesma origem. O iframe limita interferência no portfólio, mas exige atenção a foco, dimensionamento e comunicação. Registrar a escolha após o experimento.

## 6. Como o mundo funciona

### 6.1 Estado e tempo

O estado do mundo contém peixes, partículas de comida, superfície e parâmetros. Cada atualização avança por um intervalo de tempo, em vez de depender de quantos quadros a tela desenha.

Exemplo conceitual: posição é atualizada pela velocidade multiplicada pelo tempo decorrido. Ao voltar de uma aba oculta, o tempo acumulado deve ser descartado ou limitado. Caso contrário, peixes e ondas podem saltar.

Preferir simulação com passo controlado e desenho sincronizado por `requestAnimationFrame`, se o motor permitir. Confirmar o comportamento existente antes de alterar sua integração temporal.

### 6.2 Comportamento dos peixes

Cada peixe mantém posição, direção, velocidade, fase do nado e objetivo. O ciclo proposto é:

```text
Explorar <-> Deslizar
   |            |
   +--> Buscar comida --> Explorar
   |
   +--> Reagir à perturbação --> Recuperar --> Explorar
```

Uma reação temporária deve ter prazo para terminar. Comida expira, objetivos inválidos são abandonados e a velocidade tem limites. Pequenas variações são controladas para evitar tremores causados por sorteios a cada quadro.

A direção muda gradualmente. O corpo curva com a trajetória e uma onda se propaga ao longo da coluna até a cauda. Impulso e deslizamento criam variação de ritmo. Esses mecanismos podem ser estudados e ajustados no motor, sem pressupor uma implementação do zero.

### 6.3 Superfície da água

Uma grade representa a altura e o movimento da superfície. Perturbar uma região altera seu estado; a interação com células vizinhas espalha a onda. Uma parcela do movimento é amortecida para a água não acumular energia indefinidamente.

É comum alternar duas texturas: uma fornece o estado anterior, outra recebe o próximo, e seus papéis são trocados. Isso evita ler e escrever no mesmo destino durante o cálculo. Verificar a organização real do motor durante o estudo.

Ondas amplas dão movimento de fundo. Perturbações locais respondem ao ponteiro, aos peixes e à comida. A resolução dessa grade é independente da resolução final da tela e pode ser reduzida para controlar custo.

### 6.4 Luz, sombras e composição

A inclinação da superfície altera a direção da luz. Sua concentração produz cáusticas; sua passagem pelos peixes produz sombras. Essas pistas fazem um fundo simples parecer profundo.

Ordem conceitual de trabalho, não promessa de reprodução literal dos passes do motor:

1. Atualizar comportamento e posições.
2. Atualizar a superfície e calcular inclinações.
3. Preparar iluminação e oclusão.
4. Desenhar peixes, sombras e elementos do ambiente.
5. Compor água, refração e detalhes finais.

A primeira versão deve controlar intensidade e custo desses efeitos. Escamas detalhadas, dispersão de cores e brilho adicional podem ser refinados depois de o movimento e a estabilidade estarem validados.

### 6.5 Refração de conteúdo HTML

Desenhar água e peixes em uma área própria é diferente de usar a página inteira como textura. O segundo caso também precisa preservar seleção de texto, foco, cliques, rolagem e componentes do site.

Por isso, HTML-in-Canvas será um estudo opcional posterior, com detecção de capacidade e alternativa sem distorção de texto. O projeto pode ser concluído com a experiência independente funcionando bem.

## 7. Ciclo de vida da experiência

Estados previstos: `estático`, `carregando`, `executando`, `pausado` e `erro`. O controlador diferencia pausa escolhida pela pessoa de suspensão temporária por visibilidade.

| Evento | Resposta esperada |
| --- | --- |
| Abrir com movimento normal | Exibir a página editorial em repouso e aguardar ativação explícita. |
| Abrir com movimento reduzido | Manter composição estática; oferecer ativação explícita. |
| Pausar manualmente | Congelar simulação e desenho contínuo, preservando a cena. |
| Ocultar aba ou sair da área visível | Suspender atividade sem apagar a escolha de pausa. |
| Voltar à cena | Retomar somente quando a preferência e o estado manual permitirem. |
| Reiniciar | Recriar o mundo sem duplicar infraestrutura; preservar pausa manual. |
| Falhar ou perder contexto | Encerrar o que for necessário e mostrar alternativa compreensível. |
| Encerrar | Remover listeners, cancelar ciclos e liberar recursos próprios. |

Parar e recriar o motor não equivale automaticamente a pausar: pode perder posições e reconstruir o mundo. Essa diferença deve ser resolvida na prova técnica e aparecer no registro de decisões.

## 8. Decisões e alternativas

“Diretriz” registra uma orientação do planejamento; “proposta” exige experimento; “adiada” fica fora da primeira entrega. Nenhuma linha indica implementação concluída.

| ID | Decisão | Estado | Motivo e consequência |
| --- | --- | --- | --- |
| D-01 | Preservar a vista superior da referência. | Diretriz | Permite estudar água, sombras e curvas do corpo como elementos centrais. |
| D-02 | Começar pelo motor autorizado da referência. | Proposta | Reduz investigação inicial; exige compreender código compacto e delimitar adaptações. |
| D-03 | Usar WebGL2 para a cena completa. | Proposta | Adequado aos shaders de água e iluminação; precisa de alternativa estática. |
| D-04 | Manter HTML/CSS e geração estática existentes. | Diretriz | Evita migração de infraestrutura sem necessidade do produto. |
| D-05 | Separar case e demonstração. | Proposta | `/projetos/aquario/` explica; `/lab/aquario/` permite experimentar. |
| D-06 | Usar controles HTML externos ao canvas. | Diretriz | Favorece teclado, leitura de estados e manutenção. |
| D-07 | Isolar o motor em adaptador. | Proposta | Centraliza tradução de opções e gerenciamento da dependência. |
| D-08 | Preservar conteúdo sem WebGL2 ou JavaScript. | Diretriz | A demonstração gráfica não pode impedir acesso ao projeto. |
| D-09 | Refração de HTML depois da cena independente. | Adiada | Aumenta os riscos de compatibilidade e integração. |
| D-10 | Calibrar quantidade de peixes e resolução com medidas. | Proposta | Evita assumir que o desempenho do autor se repetirá aqui. |
| D-11 | Lago ornamental minimalista e naturalista, com carpas e pequenos cardumes. | Diretriz escolhida em 16/12/2026. | A opção híbrida combina a presença individual das carpas com o movimento coletivo dos peixes menores. Preserva a vista superior, a contemplação e a interação. Ver [direção artística](direcao-artistica.md). |
| D-12 | Marfim no modo claro e Jade profundo no escuro. | Diretriz escolhida em 16/12/2026. | O estudo com jade diluído no claro deu lugar à água incolor sobre marfim para preservar a luminosidade do fundo e distinguir os temas. As [duas referências](direcao-artistica.md) mantêm a mesma composição. |
| D-13 | Incluir carpas, pequenos cardumes e os dois modos visuais na V1. | Escopo escolhido em 16/12/2026. | O contraste entre nado individual e coletivo faz parte da experiência desde a estreia. Manter uma simulação compartilhada permite trocar a luz e os materiais sem recriar os animais. Ver [RF-13 e RF-14](requisitos.md#6-requisitos-funcionais). |
| D-14 | Isolar o overlay em iframe de mesma origem e gerar a adaptação a partir do original. | Adotada na Etapa 1 em 16/12/2026. | Preserva os gestos sem expor os controles aos eventos globais. Ver [testes](evidencias/etapa-01.md). |
| D-15 | Adiar o redimensionamento da grade em pausa e transferir as ondas ao retomar. | Etapa 1.1 em 16/12/2026. | Recriar as texturas vazias descartava as ondas. A cópia na GPU preserva o campo por posição relativa com reamostragem. A imagem congelada pode mudar de proporção durante a pausa. |
| D-16 | Elenco explícito com IDs e sementes visuais estáveis. | Etapa 2.1 em 16/12/2026. | A distribuição proporcional incluía Blue Tang. Uma lista permite escolher cinco carpas e oito pequenos sem fixar trajetórias. O total dimensiona o buffer gráfico. |
| D-17 | Fundo branco liso no lago claro. | Etapa 2.1 em 16/12/2026. | O marfim aparecia como manchas nas áreas transparentes da água. O branco uniforme preserva a leitura dos peixes e das sombras. |
| D-18 | Lago em toda a janela, com instruções discretas, W e alimentação por clique. | Etapa 2.1.1 em 16/12/2026. | O laboratório separado preserva os controles da prova técnica. As duas páginas compartilham o ciclo de vida da cena. |
| D-19 | Comparar as carpas em poses fixas fora da página principal. | Etapa 2.2.1 em 17/12/2026. | A captura isolada permite verificar a aparência sem variações de movimento. O jade provisório serve para avaliar contraste. |
| D-20 | Largura do tronco independente do comprimento, com perfil anatômico por indivíduo. | Etapa 2.2.2 em 17/12/2026. | Evita aplicar a escala duas vezes e mantém a mesma geometria para corpo e sombra sem aumentar os 16 valores por peixe. |
| D-21 | Ampliar a V1 para 8 carpas, 6 Blue Tangs e 35 pequenos prateados. | Planejado em 17/12/2026 para a Etapa 2.4.1. | A composição ornamental incorpora o contraste azul e amarelo e amplia o movimento coletivo. Testar dois Blue Tangs primeiro para isolar o efeito da nova espécie. |
| D-22 | Selecionar a pigmentação da Kohaku e da Tancho independentemente da semente. | Etapa 2.2.3 em 17/12/2026. | A cobertura anterior encobria as faixas brancas da Kohaku. As marcas em coordenadas locais preservam a composição durante as curvas. |
| D-23 | Desenhar os acentos pretos da Sanke independentemente das placas vermelhas. | Etapa 2.2.4 em 17/12/2026. | Preservar a separação branca e a leitura tricolor durante as curvas. |
| D-24 | Isolar o material dourado da Ogon. | Etapa 2.2.5 em 17/12/2026. | Ajustar contraste e reflexos por escama e tingir as nadadeiras sem mudar a luz global ou a variante platinada. |
| D-25 | Separar o desenho do véu do material platinado. | Etapa 2.2.6 em 17/12/2026. | Preservar a distinção entre formato das nadadeiras e pigmentação Ogon, mantendo a reprodução das capturas anteriores. |
| D-26 | Harmonizar os materiais após aplicar os perfis individuais. | Etapa 2.2.7 em 17/12/2026. | Aumentar o contraste das nadadeiras no branco sem alterar a luz do lago e preservar as comparações anteriores. |
| D-27 | Preservar o nado espontâneo e limitar a Etapa 2.3 ao susto e à alimentação. | Susto implementado em 17/12/2026. | O nado atual foi aprovado. Separar os estímulos facilita avaliar cada mudança. |
| D-28 | Reservar um grão por carpa e modular a aproximação pela distância da boca. | Etapa 2.3.3 em 17/12/2026. | Evitar alvos duplicados e facilitar a ingestão preservando a locomoção sem alimento. |
| D-29 | Liberar a reserva de comida ao detectar o início da fuga. | Etapa 2.3.4 em 17/12/2026. | Evitar uma mordida no quadro do susto sem mudar a ordem do nado no motor. |
| D-30 | Preservar o cardume de Shu Ding e limitar a Etapa 2.4 ao diagnóstico e à futura ampliação 2.4.1. | Diagnóstico concluído em 17/12/2026. | O nado atual foi aprovado. Começar com um único grupo e reavaliar a composição ao ampliar. |
| D-31 | Reutilizar duas Kohaku e uma Sanke e manter os 35 prateados em um único cardume. | Etapas 2.4.1-B a D em 17/12/2026. | A variedade atual atende à direção artística. Reutilizar os cinco modelos evita ampliar a codificação gráfica e mantém as regras de nado. |
| D-32 | Confirmar D-17 e usar Branco liso como nome do modo claro. | 17/12/2026, encerramento da Etapa 2. | O usuário confirmou a base uniforme #FFFFFF. Marfim permanece como referência histórica de composição. |
| D-33 | Usar T e o nome do tema no rodapé para alternar entre Branco liso e Jade profundo. | Etapa 3.4 em 17/12/2026. | Manter os dois conjuntos de programas gráficos no mesmo contexto permite trocar a luz sem recriar a população nem retomar uma pausa. |
| D-34 | Abrir com página editorial e ativar o lago sobre o conteúdo com W. T e o único botão no alto à direita substituem o controle de tema no rodapé de D-33. | Planejamento de 19/12/2026, [Etapa 4](interacoes-controles.md#plano). | Preservar a identidade do portfólio e a descoberta da página submersa. Manter navegação, seleção e troca de tema independentes da animação. Refração do HTML é opcional. |
| D-35 | Usar o símbolo V acima do título e mostrar apenas W, Espaço e Clique no guia. | Refinamento editorial de 19/12/2026. | Preservar os parágrafos e liberar a metade inferior nas duas resoluções de referência. O botão identifica o tema de destino. |
| D-36 | Capturar o artigo no documento principal quando houver suporte. Manter Overlay automático ou por URL. | [4.3.3-C](interacoes-controles.md#refracao), 20/12/2026. | O iframe isolado não captura o artigo externo. A troca de tema preserva a cena. Falha de captura exige recriar o lago no iframe. |
| D-37 | Usar R para reiniciar o lago ativo sem perder tema ou pausa. Manter W para abrir e encerrar. | [4.4 em 20/12/2026](interacoes-controles.md#controles). | Distinguir RF-09 de encerrar e abrir uma nova sessão. Preservar o guia editorial de três linhas e o botão único. |
| D-38 | Deslocar a porção para dentro da margem e conter a deriva dos grãos. | 4.4 em 20/12/2026. | Evitar perdas sem mudar a busca por alimento das carpas ou a distribuição central. |
| D-39 | Quando houver ponteiro de baixa precisão, substituir a lista de atalhos por um seletor nativo na seção Interações. | [4.5 em 20/12/2026](interacoes-controles.md#acessibilidade). | Permitir o ciclo completo sem teclado nem gestos ocultos, mantendo o tema como único botão. Em aparelhos híbridos os atalhos continuam disponíveis fora do seletor. |
| D-40 | Restringir D-39 ao layout móvel de até 1024 px, com ponteiro principal de baixa precisão e sem hover. | Refinamento aprovado da 4.5, 20/12/2026. | A presença de toque sozinha ocultava a lista em notebooks híbridos. Conservar as teclas e o símbolo de mouse no desktop e abrir o case local em nova aba por “Ver projeto” para preservar a sessão do Aquário. |

Alternativas consideradas: Canvas 2D facilita um protótipo simples, mas exigiria outra abordagem para os efeitos visados; Three.js pode ajudar numa futura cena 3D, mas não é necessário para usar o motor atual; sprites desenhados quadro a quadro facilitam direção de arte, mas mudam o método de deformação e iluminação. Reavaliar somente com uma necessidade concreta.

Para mudar uma decisão, registrar data, motivo, alternativas, impacto e evidência. Não apagar o motivo de uma troca relevante: ele pode se tornar parte útil do case.

## 9. Roteiro de estudo e construção

O [plano da Etapa 2](carpas-e-cardumes.md) detalha população, aparência, nado e comportamento coletivo. A V1 prevê 49 indivíduos. Os grupos menores servem como referência de comparação.

A [prova de integração](prova-integracao.md) detalha os dois primeiros estudos, incluindo a preservação do original, os testes e os critérios de passagem. As estratégias técnicas permanecem propostas até a validação.

| Ordem | Estudo | Pergunta que deve ser respondida | Material a guardar |
| --- | --- | --- | --- |
| 1 | Executar a referência isoladamente | O que funciona no nosso ambiente e o que depende do navegador? | Revisão do motor, captura e observações. |
| 2 | Ciclo de vida e isolamento | Conseguimos iniciar, pausar, retomar e encerrar sem afetar o site? | Fluxo de estados e registro das adaptações. |
| 3 | Nado sem efeitos intensos | Como trajetória, impulso e coluna produzem naturalidade? | Vídeo curto e parâmetros comparados. |
| 4 | Superfície sem peixes | Como ondas se propagam, interagem e desaparecem? | Imagem da grade ou visualização de diagnóstico. |
| 5 | Luz e profundidade | Qual contribuição visual vem de cada efeito? | Comparações com e sem sombras/cáusticas. |
| 6 | Alimentação e perturbações | As ações são compreensíveis e operáveis em todos os modos? | Registro por mouse, toque e teclado. |
| 7 | Perfis de qualidade | O que custa mais e qual redução preserva melhor a cena? | Tabela de medições por ambiente. |
| 8 | Portfólio e acabamento | A experiência se integra sem prejudicar navegação ou leitura? | Capturas finais, limitações e verificações. |

As entregas e critérios detalhados estão em [Requisitos](requisitos.md). Não há estimativa de prazo fechado: a prova técnica deve dimensionar o esforço das adaptações.

## 10. Registro do processo e das evidências

Para cada marco relevante, registrar o que mudou, por que mudou e como foi verificado. Guardar recursos de comparação com nomes legíveis, por exemplo `2026-12-xx-nado-antes-depois.mp4`, quando realmente existirem.

| Data/revisão | Problema observado | Mudança e motivo | Origem do código | Verificação | Evidência |
| --- | --- | --- | --- | --- | --- |
| A preencher | A preencher | A preencher | Referência / adaptação / autoria própria | A preencher | A preencher |

Medições devem incluir aparelho/GPU, sistema, navegador, viewport, DPR, perfil, quantidade de peixes, duração, tempo de quadro médio e percentil 95. Registrar também artefatos visuais ou falhas; números bons não substituem observação.

Evidências desejadas para o case:

- Cena completa em desktop e celular.
- Sequência mostrando impulso, curva e deslizamento.
- Comparação com e sem luz e sombras, na mesma composição.
- Alimentação e resposta à água, com legenda explicativa.
- Controle por teclado e composição com movimento reduzido.
- Tabela de desempenho com contexto e limitações.
- Diagrama da arquitetura realmente entregue.
- Crédito ao motor de origem e descrição das contribuições próprias.

Publicar somente recursos produzidos e conferidos. O vídeo local de inspiração não deve ser tratado como demonstração do nosso trabalho.

## 11. Base editorial para a página do projeto

Em 21/12/2026, Valentim aprovou os [layouts claro e escuro da P4](portfolio/p4/README.md) para desktop e celular. A composição preserva a capa ilustrativa e dá destaque à refração. Para reduzir a rolagem sem retirar evidências, os estudos e resultados compartilham espaço entre temas e os diagramas usam uma composição compacta. Os ajustes finais da P4.5 orientam os dois temas. Implementação pendente.

Na [P3.5](portfolio/p3-5/README.md), a comparação sincronizada I04 teve prioridade sobre os recortes de calibração porque mantém o instante e os peixes iguais ao alternar os modos.

Na [P3.4](portfolio/p3-4/README.md), o impulso e o instante da simulação foram fixados para que a leitura da refração independa do movimento dos peixes entre capturas.

A [P3.3](portfolio/p3-3/README.md) usa um enquadramento fixo dos dois parágrafos para evidenciar a refração em velocidade real. A gravação geral e o detalhe da alimentação complementam a leitura do motor.

A [P3.2](portfolio/p3-2/README.md) usa sequências ilustradas com texto responsivo para explicar o motor, a captura experimental e a participação da IA no desenvolvimento. A separação entre ilustração e captura permite ampliar o efeito de refração no esquema sem alterar as evidências.

Em 20/12/2026, a [P3.1](portfolio/p3-1/README.md) preservou a capa ilustrativa e priorizou a refração sobre as letras em escala original para tornar visível o aprendizado com HTML-in-Canvas. Os estudos com IA e as capturas do motor aparecem identificados separadamente.

### 11.1 Texto inicial de planejamento

Os textos abaixo descrevem a intenção atual. Ao concluir, reescrever no passado somente aquilo que foi executado, substituindo hipóteses por decisões e evidências.

**Título:** Aquário.

**Resumo proposto:** Um ambiente aquático interativo no navegador, com peixes vistos de cima, ondulações e luz em movimento.

**Contexto:** Quero explorar como uma página web pode transmitir a sensação de um ambiente vivo. A referência de Shu Ding aproxima computação gráfica e interação cotidiana: peixes, água e luz respondem à presença de quem navega.

**Desafio:** Como combinar nado orgânico, profundidade e água interativa sem comprometer a fluidez, a acessibilidade e a navegação do portfólio?

**Abordagem planejada:** Partir do estudo e da integração do motor de referência, compreender separadamente movimento, superfície e iluminação, e adaptar a experiência ao portfólio com controles acessíveis e qualidade ajustada ao dispositivo.

**Resultado:** ainda não disponível.

**Aprendizados:** ainda não disponíveis; preencher com descobertas observadas durante a construção.

### 11.2 Perguntas para escrever o case final

1. Que experiência foi efetivamente entregue e para quem?
2. Qual era o principal desafio, e como se manifestava no protótipo?
3. Que partes vieram do motor de Shu Ding e quais foram nossas contribuições?
4. Quais alternativas foram comparadas e por que a arquitetura final foi escolhida?
5. Como comportamento, corpo, luz e água contribuíram para o resultado?
6. Quais compromissos foram necessários para desempenho e compatibilidade?
7. Como teclado, toque, pausa e movimento reduzido foram verificados?
8. Quais medidas, capturas e comparações comprovam as conclusões?
9. Quais limitações permanecem e o que faria sentido desenvolver depois?

### 11.3 Mapeamento para o portfólio existente

A fonte editorial é `content/portfolio.json`; o gerador é `tools/build_portfolio.py`. Não editar o texto diretamente no HTML gerado. Os Markdown desta pasta não são importados automaticamente: são fonte de pesquisa e redação para a edição futura do JSON.

| Campo do case | Fonte neste documento | Cuidado ao publicar |
| --- | --- | --- |
| `slug`, `title` | Nome e rota atuais | Preservar `aquario` salvo decisão de migração. |
| `summary` | Resumo editorial | Descrever o que estiver disponível. |
| `context` | Contexto e referência | Citar a inspiração de forma clara. |
| `challenge` | Pergunta central e problemas observados | Usar um desafio concreto. |
| `approach` | Decisões e registro do processo | Explicar a solução final e as contribuições próprias. |
| `technologies` | Arquitetura entregue | Incluir somente tecnologias realmente usadas. |
| `role`, `period` | Registro real de autoria e datas | Preencher ao conhecer o trabalho executado. |
| `status` | Estado real do projeto | Atualmente `Conceito`; atualizar conforme a entrega. |
| `evidence` | Capturas e comparações conferidas | Usar blocos suportados pelo gerador. |
| `result` | Registro de validação | Texto com resultados verificáveis; manter `null` até existir. |
| `learnings` | Decisões e descobertas | Registrar aprendizados específicos; manter `null` até existir. |
| `links` | Demonstração e repositório | Usar destinos reais e acessíveis. |
| `cover`, `coverAlt` | Recurso visual final | Distinguir ilustração editorial de captura do produto. |

O gerador atual já oferece contexto, abordagem, evidências, resultados, aprendizados e links. `context`, `challenge`, `approach`, `result` e `learnings` são textos; `evidence` aceita uma lista de blocos, como imagem, parágrafo, diagrama e tabela; `links` usa objetos com `title` e `url`.

Para a demonstração, avaliar uma entrada em `experiments` e um template específico: a geração genérica do Lab não incorpora automaticamente um motor gráfico. Registrar a rota em `content/routes.json` pelo fluxo de geração correspondente e usar o mecanismo existente de hashes para recursos.

A legenda da capa é atualmente fixa como “Capa editorial ilustrativa.” no gerador. Se a capa passar a ser uma captura real, ajustar também essa lógica para que o case não tenha uma legenda incorreta. Recursos selecionados para publicação devem ir para `assets/`, com texto alternativo e legenda; `docs/` guarda o processo.

### 11.4 Estrutura narrativa sugerida

1. Apresentação visual e descrição curta da experiência.
2. Contexto, referência e desafio.
3. Abordagem e decisões que explicam o resultado.
4. Evidências visuais com legendas, incluindo comparações úteis.
5. Resultados, ambientes testados e limitações.
6. Aprendizados e próximos estudos.
7. Links da demonstração, repositório e crédito da referência.

A página deve explicar o trabalho para alguém que não acompanhou a conversa. Não precisa reproduzir todos os requisitos ou o diário completo; selecionar decisões e evidências que sustentem a narrativa.

## 12. Checklist para fechar a documentação e o case

- [ ] Confrontar requisitos essenciais com a implementação entregue.
- [ ] Atualizar a arquitetura para refletir os arquivos e fluxos reais.
- [ ] Registrar origem e revisão do motor incorporado.
- [ ] Distinguir estudo, adaptação e código próprio.
- [ ] Completar evidências, medições e matriz de compatibilidade.
- [ ] Registrar limitações sem apresentar metas como resultados.
- [ ] Revisar resumo, contexto, desafio e abordagem.
- [ ] Preencher resultados e aprendizados com fatos observados.
- [ ] Confirmar autoria, período, tecnologias e links.
- [ ] Conferir capa, legenda, textos alternativos e créditos.
- [ ] Atualizar o JSON, gerar o site e verificar a página resultante.

## 13. Referências de trabalho

- [Requisitos do Aquário](requisitos.md).
- [Estrutura editorial do portfólio](integracao-portfolio.md).
- [Design system](https://github.com/oovalente/valentim-portfolio/blob/main/docs/design-system-v3.md).
- [Código do site de Shu Ding](https://github.com/shuding/shud.in).
- [Motor underwater](https://github.com/shuding/shud.in/blob/main/lib/underwater/underwater.js).
- [Interface de tipos do motor](https://github.com/shuding/shud.in/blob/main/lib/underwater/underwater.d.ts).
- [Integração com a página](https://github.com/shuding/shud.in/blob/main/components/underwater.tsx).
- [Inicialização e encerramento](https://github.com/shuding/shud.in/blob/main/components/water-runner.tsx).
- [Water: explicação técnica em rascunho](https://github.com/shuding/shud.in/blob/main/app/thoughts/_articles/water.mdx).

A revisão incorporada consta no [registro de origem](../vendor/underwater/ORIGIN.md).
