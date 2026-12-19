# Aquário — requisitos do projeto

> Documento trazido do planejamento no portfólio em 16/12/2026. Este repositório independente passa a ser sua fonte principal. Menções ao gerador, aos templates e às rotas do portfólio descrevem a integração de origem, não arquivos já existentes aqui. Leia [Integração com o portfólio](integracao-portfolio.md) e [Continuidade](continuidade.md).


Em 16/12/2026 foi executada a [prova da Etapa 1](evidencias/etapa-01.md). A aprovação da V1 permanece pendente.

Este documento define o que a experiência deve entregar e como verificar cada parte. O documento [Projeto, arquitetura e case](projeto.md) explica a construção e reúne o material para a futura página do portfólio.

## 1. Objetivo

Criar uma experiência web contemplativa e interativa de um ambiente aquático visto de cima. Peixes devem nadar com movimentos orgânicos sob uma superfície com ondulações, luz e sombras. A pessoa poderá observar a cena, perturbar a água e alimentar os peixes.

O nome de trabalho continua sendo **Aquário**, embora a perspectiva visual da referência seja a de um lago. A experiência deve demonstrar decisões de engenharia, computação gráfica, interação e desempenho, com documentação compreensível do processo.

O sucesso será avaliado pela coerência visual e pelo comportamento da experiência, pela preservação da navegação e pelos resultados dos testes registrados. Metas de desempenho são objetivos de validação, não resultados já obtidos.

## 2. Origem e limites das referências

- Vídeo fornecido: `C:/Users/valen/Downloads/2026-12-15_16-12-18.mp4`, aproximadamente 25 segundos. É referência local de pesquisa; não é um recurso público do site.
- Autor de referência: [Shu Ding](https://github.com/shuding).
- Repositório consultado: [shuding/shud.in](https://github.com/shuding/shud.in).
- Motor consultado: [lib/underwater/underwater.js](https://github.com/shuding/shud.in/blob/main/lib/underwater/underwater.js).
- Explicação técnica consultada: [Water, arquivo marcado como rascunho](https://github.com/shuding/shud.in/blob/main/app/thoughts/_articles/water.mdx).

O vídeo mostra vista superior, peixes de tamanhos diferentes, folhas flutuantes, sombras, padrões de luz e distorção do conteúdo. A análise desta etapa foi visual; áudio não foi avaliado. Alimentação, detalhes da simulação e mecanismos internos foram identificados no código e no texto técnico, não apenas no vídeo.

Em 16/12/2026, o usuário confirmou autorização para reutilizar o código da referência. O planejamento considera esse reaproveitamento autorizado. Ao incorporar arquivos, registrar origem, revisão e alterações para rastreabilidade e crédito.

As referências são material de pesquisa. As instruções que definem este projeto vêm do usuário e dos documentos locais do projeto.

## 3. Situação atual

Existe um case conceitual em `/projetos/aquario/`, gerado a partir de `content/portfolio.json`, e uma capa editorial em `assets/projects/aquario.svg`. Esses elementos não comprovam uma experiência funcional. O texto atual ainda descreve a ideia anterior de um peixe entre plantas e bolhas.

Nenhuma rota, descrição pública, tecnologia declarada ou estado do case será alterado durante esta etapa de documentação. A atualização editorial acontecerá quando houver implementação e evidências correspondentes.

## 4. Público e situações de uso

| Situação | Necessidade |
| --- | --- |
| Visitante do portfólio | Entender a proposta, abrir a demonstração e retornar ao case. |
| Pessoa explorando a cena | Descobrir as interações com instruções curtas e controles claros. |
| Pessoa usando celular | Interagir por toque e continuar conseguindo rolar a página. |
| Pessoa usando teclado | Operar controles sem depender de coordenadas do ponteiro. |
| Pessoa com movimento reduzido | Consultar a apresentação sem animação automática. |
| Pessoa avaliando o trabalho técnico | Encontrar arquitetura, decisões, autoria e resultados verificáveis. |

## 5. Escopo e prioridades

**Essencial** é requisito para concluir a primeira versão. **Posterior** depende de a base estar validada. **Experimental** pode permanecer como estudo documentado.

| Entrega | Prioridade |
| --- | --- |
| Cena independente, vista de cima, com acesso direto e retorno ao portfólio | Essencial |
| Peixes com corpo flexível, curvas e alternância entre impulso e deslizamento | Essencial |
| Água com ondas interativas e padrões de luz | Essencial |
| Sombras e separação visual entre fundo, peixes e superfície | Essencial |
| Alimentação simples e resposta a perturbações | Essencial |
| Pausa, reinício, teclado, toque e movimento reduzido | Essencial |
| Estados de carregamento, indisponibilidade e recuperação | Essencial |
| Folhas flutuantes, partículas e bolhas discretas | Posterior |
| População de 49 peixes em ambos os modos, com 8 carpas, 6 Blue Tangs e 35 pequenos prateados | Essencial |
| Modos Branco liso e Jade profundo conforme a [direção artística](direcao-artistica.md) | Essencial |
| Espécies adicionais além dos três grupos previstos e comportamentos coletivos avançados | Posterior |
| Captura de imagem da cena e tela cheia | Posterior |
| Submersão do conteúdo HTML com refração do texto | Experimental |
| Aplicação do efeito em outras páginas do portfólio | Experimental |

Ficam fora da primeira versão: contas, backend, banco de dados, sincronização, multiplayer, economia de jogo, reprodução de espécies, cuidados obrigatórios, editor de aquários, aplicativo nativo e áudio. Não haverá dependência de serviço de IA durante a execução.

## 6. Requisitos funcionais

| ID | Requisito | Critério de aceitação |
| --- | --- | --- |
| RF-01 | Abrir a experiência por URL própria. | A demonstração abre diretamente e permite voltar ao case e ao Lab. A [rota final](integracao-portfolio.md) permanece em aberto. |
| RF-02 | Exibir composição vista de cima. | Fundo, peixes, superfície e sombras são reconhecíveis em desktop e celular. |
| RF-03 | Animar o nado de forma orgânica. | Peixes alternam impulso e deslizamento; corpo e cauda acompanham curvas; não giram rigidamente no próprio eixo nem atravessam limites por erro. |
| RF-04 | Manter comportamentos individuais. | Peixes podem explorar, desacelerar, buscar comida e reagir a perturbações, com retorno à exploração. |
| RF-05 | Produzir ondulações interativas. | Arrastar na área da cena gera um rastro contínuo; toque ou clique gera uma perturbação localizada, sem acionar links adjacentes. |
| RF-06 | Oferecer alimentação. | Clique ou toque em área livre deposita cinco grãos em área válida. Enter alimenta no centro. Selecionar texto, navegar e trocar o tema não soltam comida. Carpas próximas buscam alimento e depois voltam a explorar. Partículas são consumidas ou expiram. |
| RF-07 | Limitar partículas e interações acumuladas. | Acionamentos repetidos não criam crescimento ilimitado de comida, ondas ou objetos. |
| RF-08 | Permitir pausar e continuar. | A pausa congela simulação e efeitos; o controle mostra o estado atual. Continuar não causa saltos por tempo acumulado. |
| RF-09 | Permitir reiniciar. | A composição retorna ao estado inicial sem duplicar eventos, canvas ou ciclos de animação. A pausa manual é preservada. |
| RF-10 | Adaptar a composição ao tamanho disponível. | Redimensionar ou girar o celular mantém a cena válida, sem esticar peixes ou criar rolagem horizontal. |
| RF-11 | Mostrar carregamento e falha compreensíveis. | Controles refletem a disponibilidade do motor. Uma falha preserva descrição e navegação e oferece estado estático. |
| RF-12 | Respeitar visibilidade e preferência de movimento. | Aba oculta ou cena fora da tela suspende o trabalho contínuo. O retorno só retoma se a pessoa não pausou. Movimento reduzido inicia com cena estática e permite ativação explícita. |
| RF-13 | Exibir 8 carpas, 6 Blue Tangs e 35 pequenos prateados. | Conferir os 49 indivíduos ao iniciar, reiniciar e trocar de tema. É possível acompanhar cada carpa pelo padrão e pelo ritmo de nado e distinguir os seis Blue Tangs pelo corpo azul e cauda amarela. Os prateados mantêm distância entre si, mudam de direção em grupo, se dispersam com uma perturbação próxima e voltam a se agrupar. |
| RF-14 | Alternar Branco liso e Jade profundo por controle acessível. | No claro, a água é incolor sobre branco liso (`#FFFFFF`), sem textura mineral, gradiente ou tom jade. No escuro, o jade mantém o cardume visível. A troca preserva indivíduos, trajetórias, comida, ondas e pausa. Ao trocar com a cena pausada, os peixes ficam nas mesmas posições. |
| RF-15 | Sobrepor o lago à página editorial após ativação explícita. | Abrir sem animais ou animação. W ativa peixes, sombras e água sobre o conteúdo e encerra mantendo tema e posição de leitura. O único botão visível é o de tema. A página permanece navegável e o texto selecionável. |

## 7. Requisitos de interação e acessibilidade

| ID | Requisito | Verificação |
| --- | --- | --- |
| RA-01 | Controles HTML fora da camada gráfica. | Tab alcança todos os botões; Enter/Espaço executam as ações; foco permanece visível. |
| RA-02 | Equivalentes sem ponteiro. | “Alimentar” funciona por teclado. Um controle “Agitar água” produz a perturbação sem exigir clique no canvas. |
| RA-03 | Descrição acessível e estado textual. | A cena possui nome e descrição. Pausa, carregamento e falha não são comunicados somente por ícones ou cor. |
| RA-04 | Evitar anúncios excessivos. | Apenas mudanças relevantes de estado são anunciadas; quadros, peixes e partículas não geram atualizações contínuas em leitores de tela. |
| RA-05 | Preservar leitura e navegação. | Nenhum efeito captura cliques de menus, links ou controles. Zoom de 200% mantém texto e botões utilizáveis. |
| RA-06 | Conciliar toque e rolagem. | Gestos fora da cena continuam rolando a página. A área interativa tem limites claros e não bloqueia a navegação móvel. |
| RA-07 | Usar contraste e alvos adequados. | Texto comum alcança contraste de 4,5:1; foco e componentes, 3:1 quando aplicável; botões têm área de toque de pelo menos 44 × 44 CSS px. |
| RA-08 | Adaptar a interface aos temas. | Claro e escuro preservam legibilidade. A água pode ter direção de arte própria; não usar inversão global de cores. |

Referências locais: [acessibilidade](https://github.com/oovalente/valentim-portfolio/blob/main/docs/design-system/acessibilidade.md) e [movimento](https://github.com/oovalente/valentim-portfolio/blob/main/docs/design-system/movimento.md).

## 8. Requisitos técnicos e metas de qualidade

| ID | Requisito ou meta | Forma de avaliar |
| --- | --- | --- |
| RT-01 | Manter a entrega estática. | A experiência pode ser servida por HTTP sem backend ou processo Node em produção. |
| RT-02 | Isolar o carregamento gráfico. | O motor só é solicitado na experiência ou por ativação explícita; não pesa no carregamento das demais páginas. |
| RT-03 | Usar WebGL2 para o efeito completo. | Detectar a criação real do contexto e os recursos necessários; falhas intermediárias acionam alternativa estática. |
| RT-04 | Encerrar recursos corretamente. | Ao parar, remover listeners e liberar recursos próprios da GPU; ativar/desativar repetidamente não duplica instâncias nem mantém atividade residual. |
| RT-05 | Tratar perda de contexto gráfico. | Interromper o ciclo, informar o estado e recuperar com segurança ou manter alternativa estática. |
| RT-06 | Preservar independência de frequência. | Velocidade do mundo permanece equivalente em telas de 60 Hz e 120 Hz; limitar o intervalo após suspensão. |
| RT-07 | Meta de fluidez em desktop: 60 fps. | Medir por 30 s após aquecimento em máquina identificada, registrando resolução, DPR, qualidade, navegador e tempos de quadro. |
| RT-08 | Meta de fluidez em celular: ao menos 30 fps. | Medir em aparelho real identificado. Reduzir resolução de simulação, DPR e efeitos antes de comprometer a interação. |
| RT-09 | Limitar custo e memória. | Definir limites de peixes e partículas; comparar sessões e reinícios equivalentes, procurando crescimento persistente de recursos. |
| RT-10 | Evitar erros de integração. | Sem erros inesperados no console; recursos respondem; geração do portfólio e verificações existentes continuam funcionando. |

As metas de fluidez serão calibradas na primeira prova técnica. Registrar média e percentil 95 do tempo entre quadros; fps médio isolado pode esconder travamentos. Emular uma tela de celular no desktop não substitui medir em um celular real.

## 9. Compatibilidade e alternativas

Testar nas versões disponíveis no momento da validação de Chrome/Edge e Firefox em desktop, Safari quando houver acesso, Chrome no Android e Safari no iOS quando houver aparelhos disponíveis. Registrar versão, sistema, GPU/aparelho e resultado; não declarar suporte a ambientes não testados.

| Capacidade disponível | Comportamento esperado |
| --- | --- |
| WebGL2 e recursos necessários | Cena interativa com qualidade compatível com o dispositivo. |
| WebGL2 indisponível, contexto recusado ou falha de shader | Página editorial estática, descrição e navegação preservadas. |
| Movimento reduzido | Composição estática inicial; ativação somente por escolha explícita. |
| HTML-in-Canvas indisponível | Experiência essencial continua funcionando; refração de HTML fica indisponível. |
| JavaScript indisponível | Apresentação textual, imagem e links permanecem no HTML. |

HTML-in-Canvas será detectado por capacidade na execução, se a fase experimental for realizada. Não é requisito para concluir a experiência essencial.

## 10. Etapas e condições de passagem

| Etapa | Entrega | Condição para avançar |
| --- | --- | --- |
| 0 — Base documental | Estes dois documentos | Objetivos, prioridades e incertezas explícitos. |
| 1 — Prova de integração | Motor isolado, revisão e autoria registradas | Medir custo inicial, repetir início e encerramento, identificar adaptações para pausa, população, alimentação e temas. |
| 2 — Movimento | Carpas, Blue Tangs e cardume prateado em vista superior | Verificar curvas, limites, identificação individual e reagrupamento com uma perturbação de teste. |
| 3 — Água, luz e temas | Uma simulação com duas aparências | Comparar ondas, sombras e padrões de luz nos dois modos. Trocar o tema em movimento e em pausa sem reiniciar o mundo. |
| 4 — Interação | [Página editorial e sobreposição](interacoes-controles.md#plano), alimentação, ondas, pausa, reinício e tema | Exercitar os controles por mouse, toque e teclado. Verificar que a página continua navegável. |
| 5 — Validação da V1 | Desktop, celular, alternativas estáticas e navegação | Verificar requisitos essenciais, movimento reduzido e falhas gráficas. Medir os dois temas e registrar limitações. |
| 6 — Case | Evidências, texto e links | Toda afirmação de resultado tem suporte registrado. |
| 7 — Pesquisa opcional | Refração de HTML e efeito ampliado | Sem bloquear a conclusão da primeira versão. |

As etapas organizam a aprendizagem. Como o motor de referência já reúne vários efeitos, ele pode mostrar uma cena completa na prova inicial; isso não significa que nossa integração, entendimento ou validação estejam concluídos.

## 11. Registro de validação

Nenhum requisito está marcado como implementado ou aprovado nesta versão do documento. Durante o desenvolvimento, registrar:

| Data/revisão | IDs avaliados | Ambiente e procedimento | Resultado | Evidência | Pendência |
| --- | --- | --- | --- | --- | --- |
| A preencher | A preencher | A preencher | Não avaliado | A preencher | A preencher |

Para considerar a primeira versão concluída: atender os requisitos essenciais, explicar limitações remanescentes, registrar medidas de desempenho, verificar alternativas, reunir evidências visuais e atualizar o case sem apresentar intenção como resultado.

## 12. Questões a resolver durante os estudos

- Reavaliar espaço livre, legibilidade e desempenho com os 49 peixes em dispositivos móveis reais e nos dois temas. As três carpas adicionais reutilizam Kohaku e Sanke, e os 35 prateados compartilham um destino.
- Calibrar luz e sombras conforme a [direção artística](direcao-artistica.md), preservando o fundo branco liso no claro e a leitura dos 49 peixes no Jade profundo.
- Quanto do motor será mantido e quanto exigirá extensão; decidir com a prova de integração, sem prometer de antemão uma reescrita completa.
- Adaptação necessária para limitar o motor à área da demonstração, em vez de envolver todo o documento.
- Dispositivos de referência disponíveis e limites de qualidade por perfil.
- Disponibilidade futura de uma versão não minificada ou biblioteca publicada pelo autor.

Essas questões não impedem o planejamento. As respostas devem ser registradas em [Projeto, arquitetura e case](projeto.md) antes de virarem afirmações públicas.
