# Continuidade do Aquário

Última atualização: 16/12/2026.

## Estado atual

**Etapa 2 em planejamento.** O [PR #1](https://github.com/oovalente/aquario/pull/1) integrou a prova e a estabilização à main em `fe9b32a`. Ver [relatório](evidencias/etapa-01.md). A aplicação ainda executa a população da Etapa 1.

O usuário autorizou apenas a prova de integração.

## Contexto que deve sobreviver à conversa

O Aquário nasceu como um conceito no portfólio `oovalente/valentim-portfolio`. A primeira descrição mencionava um peixe entre plantas e bolhas. A referência em vídeo esclareceu a direção: ambiente aquático visto de cima, com água realista, peixes de corpo flexível, sombras e luz no fundo.

O autor da referência é Shu Ding. A pesquisa localizou `lib/underwater/underwater.js`, os componentes de integração e o artigo em rascunho `Water` em `shuding/shud.in`. O usuário confirmou autorização de reaproveitamento; a discussão não precisa ser reaberta por falta de licença declarada no repositório consultado. A procedência e as contribuições devem continuar registradas.

O vídeo foi examinado visualmente por amostragem. Não foi analisado o áudio. Características internas e alimentação foram identificadas no código/texto técnico, e não inferidas somente das imagens.

## O que já foi feito

- Documentação de requisitos funcionais, acessibilidade, compatibilidade e desempenho.
- Arquitetura conceitual, vocabulário, organização proposta de arquivos e ciclo de vida.
- Identificação das limitações declaradas da API do motor de referência.
- Registro de decisões propostas e questões ainda abertas.
- Roteiro para reunir evidências e transformar o trabalho em um case.
- Preparação de uma base independente do portfólio, com instruções para próximas conversas.

## Decisões e limites atuais

| Tema | Estado |
| --- | --- |
| Vista superior e foco em água, nado e luz | Direção escolhida para o planejamento. |
| Nome | Aquário; o nome é mantido mesmo com aparência de lago. |
| Motor de referência | Original preservado e adaptação local testada no Chrome. |
| Tecnologia | HTML/CSS, módulos JavaScript e WebGL2 propostos; sem framework escolhido. |
| Backend | Fora do escopo inicial. |
| HTML-in-Canvas | Experimental, posterior à cena independente. |
| Identidade visual | Lago ornamental minimalista e naturalista com carpas e pequenos cardumes. A [direção artística](direcao-artistica.md) reúne os conceitos definitivos de Marfim (água incolor) e Jade profundo. Quantidades e calibração gráfica permanecem abertas. |
| Publicação e URL da demo | Não definidas. Criar o repositório não publica uma aplicação. |
| Portfólio | Case existente continua conceitual; publicação editorial futura. |

## Próximo passo

Revisar as [cinco fichas da Etapa 2.1](fichas-carpas.md) junto ao [plano de população](carpas-e-cardumes.md). Após autorização para implementar, começar pela identidade reproduzível. Permanecem em aberto toque e rolagem em celular, outro motor de navegador, sessões prolongadas e medição de memória gráfica.

A execução e os testes estão no [README](../README.md).

## Arquivos de referência e disponibilidade

- Requisitos e projeto: disponíveis neste repositório, em `docs/`.
- Vídeo original: `2026-12-15_16-12-18.mp4`, originalmente em `C:/Users/valen/Downloads/`. Não está versionado. Se ainda existir na mesma máquina, pode ser consultado; caso contrário, a inspeção da mídia dependerá de acesso ao arquivo novamente.
- Repositório do portfólio e contrato de integração: descritos em `docs/integracao-portfolio.md`.
- Links técnicos e autoria: `REFERENCES.md`.

## Validação desta base

As cinco pranchas conceituais foram conferidas visualmente e vinculadas às fichas individuais em `docs/fichas-carpas.md`. A aplicação continua na Etapa 1.1.

Em 16/12/2026, foram documentados os cinco indivíduos, os parâmetros propostos e os testes de reconhecimento, ritmo e reação. A revisão documental conferiu os caminhos locais e as referências de anatomia e pigmentação. As quantidades e os perfis ainda não foram testados na aplicação.

Em 16/12/2026, a Etapa 1.1 revisou a pausa em redimensionamentos, o encerramento com erro e a preservação das evidências. Foram exercitados a troca real de abas no Chrome, o gerador em diretório temporário e 50 ciclos de estabilidade.

Em 16/12/2026 foram verificados SHA-256, ciclo de vida, pausa, gestos, falhas e cadência dos quadros. Os resultados valem apenas para o ambiente registrado.

## Como atualizar este arquivo

A cada etapa, substituir o estado e o próximo passo por informações atuais, sem acumular um histórico de conversa inteiro. Registrar data, mudanças concretas, validação, impedimentos e decisões pendentes. Detalhes duradouros devem ir aos requisitos ou ao projeto; resultados e evidências devem ter seus arquivos próprios quando produzidos.
