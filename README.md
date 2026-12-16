# Aquário

Experiência web de um ambiente aquático visto de cima, inspirada no trabalho de [Shu Ding](https://shud.in/): peixes com nado orgânico, água interativa, iluminação e sombras.

**Estado: planejamento. Ainda não existe aplicação executável neste repositório.** A etapa atual é compreender a construção e registrar requisitos e decisões antes de implementar.

## Comece por aqui

1. [Continuidade e próximo passo](docs/continuidade.md): contexto para retomar em outra conversa.
2. [Requisitos](docs/requisitos.md): escopo, funcionalidades e critérios de aceitação.
3. [Projeto e arquitetura](docs/projeto.md): construção, ferramentas e base para o futuro case.
4. [Integração com o portfólio](docs/integracao-portfolio.md): relação entre este projeto e o site pessoal.
5. [Referências e autoria](REFERENCES.md): origem do motor e regras de rastreabilidade.

Agentes de desenvolvimento devem ler também [AGENTS.md](AGENTS.md).

## Visão da arquitetura

```text
Pessoa -> controles HTML -> controlador -> adaptador -> motor WebGL2
                                                       |
                          comportamento -> peixes -----+
                          comida --------> objetivos   |
                          peixes/toques -> água        |
                          água + peixes -> luz/sombras |
                                                       v
                                                imagem no canvas
```

HTML/CSS e JavaScript em módulos são a base proposta. WebGL2 executa os efeitos gráficos. O primeiro estudo técnico avaliará a integração do motor `underwater` da referência, incluindo isolamento, pausa, alimentação e encerramento. Não foi decidido reescrever o motor nem adotar um framework.

## Como continuar em outra conversa

Abra este repositório como projeto no Codex e envie:

> Leia AGENTS.md e os documentos indicados no README. Retome pelo estado e próximo passo de docs/continuidade.md. Primeiro explique seu entendimento e as pendências. Ainda estamos planejando; não comece a implementar até eu pedir.

A conversa anterior não precisa estar disponível: as decisões relevantes devem permanecer nos arquivos. Ao terminar cada etapa futura, atualizar o documento de continuidade com o que foi feito, como foi verificado e o próximo passo.

## Desenvolvimento e validação

Não há dependências para instalar, servidor da aplicação, build ou testes de runtime nesta etapa. A validação atual é documental: links locais, coerência entre documentos e separação entre propostas e resultados.

Os comandos de desenvolvimento serão documentados quando a base executável for escolhida. Não interpretar comandos do portfólio de origem como infraestrutura já existente neste repositório.

## Relação com o portfólio

O desenvolvimento do Aquário fica concentrado aqui. O [portfólio](https://github.com/oovalente/valentim-portfolio) continua responsável pela página de apresentação do projeto. A demonstração poderá ser hospedada separadamente e ligada ao Lab; URL e publicação ainda serão definidas.

Requisitos e arquitetura foram inicialmente escritos no portfólio em 16/12/2026 e trazidos para este repositório para continuidade independente.
