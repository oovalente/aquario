# Aquário

Experiência web de um ambiente aquático visto de cima, inspirada no trabalho de [Shu Ding](https://shud.in/): peixes com nado orgânico, água interativa, iluminação e sombras.

**Etapa 4.6 — [Validação conjunta](docs/validacao-conjunta.md).** Ícone V na aba e botão de tema com os destinos Escuro e Claro. Comparação das quatro composições em duas larguras, navegação até o case local e medições com 49 peixes.

**Etapa 4.5 — [Responsividade e acessibilidade](docs/interacoes-controles.md#acessibilidade).** No desktop, consulte o guia de teclado e mouse. No modo móvel, abra “Ações do lago” na seção Interações. A página permanece em repouso até a ativação.

**Etapa 4.4 — [Atalhos, gestos e alimentação](docs/interacoes-controles.md#controles).** R reinicia o lago ativo mantendo o tema e a pausa. Os cinco grãos ficam dentro da área do lago, inclusive nos cantos.

**Etapa 4.3.3-E — [Validação de compatibilidade e desempenho](docs/validacao-refracao.md).** Chrome e Edge usaram captura e Firefox usou Overlay nas versões testadas no Windows.

**Etapa 4.3.3-C — [Refração integrada](docs/interacoes-controles.md#refracao).** Pressione W e mova o ponteiro sobre o artigo. Quando HTML-in-Canvas está disponível, a água deforma a página nos dois temas. Para comparar com o [Overlay local](http://127.0.0.1:8765/?modo=overlay), acrescente `?modo=overlay` à URL.

**Etapa 4.3.2 — [Água e luz sobre a página](docs/interacoes-controles.md#agua-editorial).** Com W ativo, mova o ponteiro sobre os parágrafos ou pressione A para ver as ondas. A luz atravessa o conteúdo. No Overlay, as letras permanecem no lugar.

**Etapa 4.3.1 — [Peixes e sombras sobre o conteúdo](docs/interacoes-controles.md#peixes).** Pressione W para ativar a camada transparente. O texto continua selecionável. Clique em área livre para alimentar.

**Etapa 4.2 — Página editorial implementada.** Veja as [quatro pranchas editoriais](docs/direcao-artistica.md#página-editorial-e-aquário-ativo) e o [plano de sobreposição](docs/interacoes-controles.md#plano). A página permanece estática até a ativação.

**Etapa 4.1 — [Diagnóstico das interações](docs/interacoes-controles.md).** Revisão dos controles, alimentação nas bordas, foco e alvos de toque. Sem mudanças na experiência.

**Etapa 3.5 — [Validação de água, iluminação e temas](docs/evidencias/etapa-3-5/README.md).** Os ensaios locais de 30 s com 49 peixes atingiram 60 FPS nos dois temas. A meta em celular físico permanece aberta.

**Etapa 3.4 — [Troca de tema](docs/agua-luz-temas.md#troca).** Use **T** ou selecione a lua ou o sol no alto à direita. Funciona em repouso, em movimento e durante a pausa. A página inicial abre no branco e `jade.html` abre no Jade. Encerrar com W mantém a escolha até recarregar a página.

**Etapa 3.3 — [Jade profundo](docs/agua-luz-temas.md#jade).** Abra [a prévia escura](http://127.0.0.1:8765/jade.html) com o servidor local ativo. W inicia ou encerra. A página inicial continua branca. Para gerar as três imagens de repouso do Jade, execute `python tools/tangs.py --capturar --jade`. A comparação em `python tools/ondas.py` também requer os commits locais `83915ee` e `c2666ee`.

**Etapa 3.2 — [Luz e sombras](docs/agua-luz-temas.md#luz).** O lago usa luz lateral nos flancos e preserva a sombra projetada sobre o branco. A cena de repouso também foi atualizada.

**Etapas 3.1-B e C — [Contraste das ondas e efeitos de luz](docs/agua-luz-temas.md).** A água usa o relevo simulado para revelar cristas, cáusticas e cintilações. O modo claro mantém o fundo branco liso `#FFFFFF`, com água incolor.

**Etapa 2.5-A — Validação técnica.** [Resultados de estabilidade, alimentação e desempenho](docs/evidencias/etapa-2.5-a.md). Para medir as quatro populações, rode medir_populacoes.py isoladamente. O teste lê também as revisões locais cc7884a e 9c23fa1.

**Etapas 2.4.1-B a D — População de 49 peixes.** Duas Kohaku e uma Sanke reutilizam as formas e pinturas existentes. Consulte a [validação com 49 indivíduos](docs/carpas-e-cardumes.md#populacao-final).

**Etapa 2.4.1-A — Primeiro par de Blue Tangs.** Os dois novos peixes usam o perfil original de Shu Ding. Consulte os [testes com 15 indivíduos](docs/carpas-e-cardumes.md#blue-tangs).

**Etapa 2.4-A — Diagnóstico do cardume.** Mantivemos as cinco carpas e os oito prateados com o comportamento coletivo de Shu Ding. Consulte os [resultados e o plano de ampliação](docs/carpas-e-cardumes.md#diagnostico-cardume).

**Etapa 2.3.4 — Susto durante a alimentação.** A carpa libera o grão no quadro em que começa a fuga. O teste conjunto usa a revisão local `bbc663d` como referência.

**Etapa 2.3.3 — Alimentação das carpas.** Um clique solta cinco grãos. As carpas distribuem os alvos e reduzem a velocidade perto da comida. Os testes de alimentação e susto usam a revisão local `f40ba86` para comparar com a Etapa 2.3.2.

**Etapa 2.3.2 — Susto das carpas.** O cursor lento provoca um desvio leve. Passagens rápidas próximas podem provocar uma arrancada com mergulho temporário. O teste de nado usa a revisão local `f34ad3c` como referência.

**Etapa 2.2.7 — Harmonização das cinco carpas.** O [comparador](http://127.0.0.1:8765/comparacao.html) abre no conjunto, permite trocar a pose e o fundo, ocultar nomes e preserva as comparações de pigmentação e anatomia anteriores. Consulte o [método de captura](docs/carpas-e-cardumes.md#referencias).

**Experiência imersiva.** Oito carpas, seis Blue Tangs e 35 prateados. Consulte o [registro da população](docs/carpas-e-cardumes.md), a [prova de integração](docs/evidencias/etapa-01.md) e a [procedência do motor](vendor/underwater/ORIGIN.md).

O teste de alimentação usa também a população de 13 peixes da revisão local `cc7884a`. O comparador mantém os cinco modelos de referência.

## Comece por aqui

1. [Continuidade e próximo passo](docs/continuidade.md): contexto para retomar em outra conversa.
2. [Requisitos](docs/requisitos.md): escopo, funcionalidades e critérios de aceitação.
3. [Projeto e arquitetura](docs/projeto.md): construção, ferramentas e base para o futuro case.
4. [Integração com o portfólio](docs/integracao-portfolio.md): relação entre este projeto e o site pessoal.
   - [P4 encerrada — pranchas aprovadas do case](docs/portfolio/p4/README.md) em desktop e celular, nos temas claro e escuro.
5. [Referências e autoria](REFERENCES.md): origem do motor e regras de rastreabilidade.

Agentes de desenvolvimento devem ler também [AGENTS.md](AGENTS.md).

## Visão da arquitetura

```text
Pessoa -> teclado e gestos -> controlador -> adaptador -> motor WebGL2
                                                       |
                          comportamento -> peixes -----+
                          comida --------> objetivos   |
                          peixes/toques -> água        |
                          água + peixes -> luz/sombras |
                                                       v
                                                imagem no canvas
```

A página usa módulos JavaScript, instruções em HTML e uma cena WebGL2 no documento principal ou, no Overlay, em iframe de mesma origem. A [lista de indivíduos](src/fish/population.mjs) é recriada ao iniciar. A posição inicial e os padrões são definidos. As trajetórias variam.

## Como continuar em outra conversa

Abra este repositório como projeto no Codex e envie:

> Leia AGENTS.md e os documentos indicados aqui. Retome por docs/continuidade.md. Não avance à Etapa 5 sem pedido explícito.

A conversa anterior não precisa estar disponível: as decisões relevantes devem permanecer nos arquivos. Ao terminar cada etapa futura, atualizar o documento de continuidade com o que foi feito, como foi verificado e o próximo passo.

## Desenvolvimento e validação

Na raiz do repositório, com Python 3, execute:

```powershell
python -m http.server 8765 --bind 127.0.0.1
```

Abra [o Aquário](http://127.0.0.1:8765/). A página abre em repouso, com apresentação e guia de atalhos. **W** inicia ou encerra, **R** reinicia a cena ativa, **Espaço** pausa ou retoma, **Enter** alimenta no centro e **A** agita a água. Um clique ou toque em área livre solta cinco grãos naquele ponto. O ponteiro continua agindo na simulação. Em janelas de até 1024 px com ponteiro principal de baixa precisão e sem dispositivo com suporte a hover, o seletor “Ações do lago” substitui a lista de atalhos. Permite iniciar, pausar, continuar, agitar a água, alimentar no centro, reiniciar e encerrar.

[Ver projeto](http://127.0.0.1:4173/projetos/aquario/) abre a página do Aquário no portfólio local em uma nova aba. Para servi-lo a partir da pasta do Aquário, execute em outro terminal `python -m http.server 4173 --bind 127.0.0.1 --directory ../valentim-portfolio`.

O [laboratório](http://127.0.0.1:8765/laboratorio.html) conserva os controles da prova técnica e o gesto de manter pressionado. Use Ctrl+C no terminal para encerrar o servidor. A cena requer WebGL2. O navegador usa os arquivos locais sem build.

Para repetir os testes em outro terminal, use Chrome e Playwright para Python (versão testada 1.66.0). Cada medição grava um novo diretório em `resultados-locais/`, ignorado pelo Git. A página usa capturas da cena em três proporções. O laboratório mantém a [captura da população](assets/populacao.png). Para renovar as quatro capturas de repouso, use `python tools/tangs.py --capturar`. O script medir.py conserva a referência de cinco peixes da Etapa 1.

```powershell
python tools/ondas.py
python tools/anatomia.py
python tools/comparar_carpas.py --anterior
python tools/comparar_carpas.py --anatomia
python tools/comparar_carpas.py --kohaku-tancho
python tools/comparar_carpas.py --sanke
python tools/comparar_carpas.py --ogon
python tools/comparar_carpas.py --butterfly
python tools/harmonia.py
python tools/comparar_carpas.py
python tools/editorial.py
python tools/medir_refracao.py  # executar sozinho, com Chrome
# Para a matriz completa, usar Chrome e Edge locais e o Firefox do Playwright
$env:PLAYWRIGHT_BROWSERS_PATH="$PWD/resultados-locais/browsers"
python -m playwright install firefox
python tools/compatibilidade_refracao.py
python tools/refracao.py  # integração e falhas simuladas no Chrome
python tools/captura_html.py  # prova isolada, requer HTML-in-Canvas
python tools/sobreposicao.py
python tools/agua_editorial.py
python tools/imersao.py
python tools/susto.py
python tools/alimentacao.py
python tools/acessibilidade.py
python tools/controles.py
python tools/conjunta.py  # requer também o portfólio local em 4173
python tools/destino_alimento.py
python tools/reacoes.py
python tools/cardume.py
python tools/tangs.py
python tools/populacao.py
python tools/verificar.py
python tools/regressao.py
python tools/gestos.py
python tools/abas.py
python tools/abas.py --temas
python tools/validar_temas.py
python tools/medir_populacoes.py --temas
python -O tools/adaptar.py --check
python tools/medir_populacoes.py
python tools/medir.py original
python tools/medir.py adaptado
```

O teste de ondas requer NumPy, Pillow e as revisões locais `798e55e`, `49a4efa`, `83915ee` e `9954d1f`. As comparações ficam em `resultados-locais/ondas/`.

O teste de abas abre uma janela do Chrome no Windows com perfil temporário e servidor próprio em porta local livre. Aguarde as duas trocas automáticas sem interagir. O teste de estabilidade executa 50 ciclos. Para medir desempenho, rode cada medição separadamente.

A opção `--check` compara uma regeneração temporária byte a byte. Para regenerar a cópia adaptada no repositório, execute `python tools/adaptar.py`.

## Relação com o portfólio

O desenvolvimento do Aquário fica concentrado aqui. O [portfólio](https://github.com/oovalente/valentim-portfolio) continua responsável pela página de apresentação do projeto. A demonstração poderá ser hospedada separadamente e ligada ao Lab; URL e publicação ainda serão definidas.

Requisitos e arquitetura foram inicialmente escritos no portfólio em 16/12/2026 e trazidos para este repositório para continuidade independente.
