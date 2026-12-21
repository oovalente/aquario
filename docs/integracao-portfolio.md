# Relação entre Aquário e portfólio

## Responsabilidades

- `oovalente/aquario`: documentação principal, implementação, recursos da experiência, validação e evidências.
- [oovalente/valentim-portfolio](https://github.com/oovalente/valentim-portfolio): apresentação profissional, página do case, capa, narrativa e acesso à demonstração.

Depois da separação, os documentos deste repositório são a fonte principal do Aquário. Cópias antigas em `docs/aquario/` no portfólio representam a etapa de planejamento original; evitar mantê-las como duas especificações concorrentes.

## Layout aprovado em 21/12/2026

O [encerramento da P4](portfolio/p4/README.md) reúne as pranchas aprovadas nos dois temas e as decisões comuns a desktop e celular. A P5 aguarda autorização. O tema do site e os temas demonstrados nas capturas são independentes.

A [revisão da P3.5](portfolio/p3-5/README.md) reúne as legendas propostas e indica onde estão as alternativas textuais. Os recortes de calibração ficam como reserva.

A [comparação I04](portfolio/p3-4/README.md) complementa o vídeo da refração com o mesmo recorte nos dois modos e temas.

Os [vídeos da P3.3](portfolio/p3-3/README.md) estão disponíveis para revisão local. A abertura mantém a capa ilustrativa e o capítulo de HTML-in-Canvas recebe o detalhe da refração.

Os [diagramas da P3.2](portfolio/p3-2/README.md) acompanham os capítulos 2, 3 e 4.

A [prova de enquadramentos da P3.1](portfolio/p3-1/README.md) reúne os originais para revisão editorial e preserva a capa ilustrativa no portfólio.

## Estrutura existente no portfólio

O site é estático, com HTML/CSS e JavaScript em módulos. Seu conteúdo é mantido em `content/portfolio.json` e as páginas são geradas por `tools/build_portfolio.py`.

O case atual está em `/projetos/aquario/`, com estado `Conceito`. A capa `assets/projects/aquario.svg` é uma ilustração editorial, não uma captura de produto. Nenhum desses arquivos é parte da aplicação independente neste repositório.

Na implementação original do planejamento, `/lab/aquario/` era a rota sugerida para a demonstração dentro do portfólio. Com o repositório independente, precisamos escolher entre hospedagem própria com link a partir do Lab, integração de arquivos construídos ou incorporação isolada. Essa escolha não foi feita.

## Publicação futura do case

Usar o mapeamento editorial de `projeto.md`: contexto, desafio, abordagem, evidências, resultados, aprendizados, tecnologias e links. Os documentos Markdown não são importados automaticamente pelo gerador do portfólio.

Ao fechar o projeto, editar o JSON no repositório do portfólio e gerar as páginas lá. Não editar diretamente o HTML gerado nem executar os comandos de geração neste repositório, que não contém esse gerador.

O gerador consultado suporta `evidence` com blocos de imagem, parágrafo, diagrama e tabela. Mermaid pode ser útil para documentar a arquitetura aqui, mas o portfólio não o renderiza automaticamente; exportar um recurso visual quando necessário.

A legenda da capa no gerador é atualmente fixa como “Capa editorial ilustrativa.”. Se a capa final usar uma captura real, revisar também essa legenda.

## Referências do site de origem

- [README](https://github.com/oovalente/valentim-portfolio/blob/main/README.md).
- [Estrutura editorial](https://github.com/oovalente/valentim-portfolio/blob/main/docs/portfolio-pages.md).
- [Design system](https://github.com/oovalente/valentim-portfolio/blob/main/docs/design-system-v3.md).
- [Acessibilidade](https://github.com/oovalente/valentim-portfolio/blob/main/docs/design-system/acessibilidade.md).
- [Movimento](https://github.com/oovalente/valentim-portfolio/blob/main/docs/design-system/movimento.md).

Esses caminhos documentam a estrutura local observada em 16/12/2026. Sua disponibilidade remota depende de o portfólio ter publicado esses arquivos e da branch usada; o Aquário não depende desses links para executar.
