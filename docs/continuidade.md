# Continuidade do Aquário

Última atualização: 16/12/2026.

## Estado atual

**Planejamento e documentação. Não há implementação, motor incorporado, demonstração publicada ou medições locais.**

O usuário quer compreender os requisitos, a arquitetura e as decisões antes de começar a implementar. Solicitou um repositório público independente em `oovalente/aquario` e pretende continuar em outro chat.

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
| Motor de referência | Reaproveitamento autorizado; integração ainda não testada. |
| Tecnologia | HTML/CSS, módulos JavaScript e WebGL2 propostos; sem framework escolhido. |
| Backend | Fora do escopo inicial. |
| HTML-in-Canvas | Experimental, posterior à cena independente. |
| Identidade visual | Lago ornamental minimalista e naturalista com carpas e pequenos cardumes. A [direção artística](direcao-artistica.md) reúne os conceitos definitivos de Marfim (água incolor) e Jade profundo. Quantidades e calibração gráfica permanecem abertas. |
| Publicação e URL da demo | Não definidas. Criar o repositório não publica uma aplicação. |
| Portfólio | Case existente continua conceitual; publicação editorial futura. |

## Próximo passo

Definir se os cardumes entram na primeira entrega ou em etapa posterior. A arquitetura já foi discutida. Ao delimitar a futura prova técnica, considerar os seguintes pontos:

1. Como controlador, adaptador e motor se dividem.
2. O que pode ser usado da referência e quais extensões ainda são hipóteses.
3. Como avaliar isolamento em contêiner versus documento próprio/iframe.
4. Como validar pausa real, alimentação por controles e liberação de recursos.
5. Quais evidências e medidas guardar desde o primeiro experimento.

Quando o usuário pedir para implementar, começar por uma prova isolada de integração, fixando a revisão da referência. Não iniciar essa prova apenas por abrir uma nova conversa.

## Arquivos de referência e disponibilidade

- Requisitos e projeto: disponíveis neste repositório, em `docs/`.
- Vídeo original: `2026-12-15_16-12-18.mp4`, originalmente em `C:/Users/valen/Downloads/`. Não está versionado. Se ainda existir na mesma máquina, pode ser consultado; caso contrário, a inspeção da mídia dependerá de acesso ao arquivo novamente.
- Repositório do portfólio e contrato de integração: descritos em `docs/integracao-portfolio.md`.
- Links técnicos e autoria: `REFERENCES.md`.

## Validação desta base

Em 16/12/2026, as decisões D-11 e D-12 definiram a identidade do lago e os dois temas. As artes conceituais estão em `docs/conceitos/`. A validação documental abrange os links locais e a integridade das cópias dos PNGs. A comparação com a aplicação fica para a futura prova técnica.

A preparação inclui conferência dos links locais e do fechamento dos blocos Markdown. Nenhum teste gráfico, teste de aplicação ou medição de desempenho foi realizado, pois ainda não existe runtime.

## Como atualizar este arquivo

A cada etapa, substituir o estado e o próximo passo por informações atuais, sem acumular um histórico de conversa inteiro. Registrar data, mudanças concretas, validação, impedimentos e decisões pendentes. Detalhes duradouros devem ir aos requisitos ou ao projeto; resultados e evidências devem ter seus arquivos próprios quando produzidos.
