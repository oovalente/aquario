# 4.6 — Validação conjunta das interações

20/12/2026 · medições e regressões iniciais em `c9154d8` · Windows 11 · Chrome 159.0.8154.110

No fechamento da etapa, as duas páginas receberam o V da marca como ícone da aba. O botão indica “Escuro” ou “Claro” como destino. Jade profundo continua sendo o nome da paleta. As capturas abaixo foram renovadas após esses ajustes. As medições originais permanecem registradas na revisão indicada acima.

## Quatro estados em duas larguras

O [teste conjunto](../tools/conjunta.py) usa o Aquário na porta 8765 e o projeto do portfólio na porta 4173. As capturas ativas foram feitas cerca de um segundo depois da inicialização, com os 49 peixes em movimento. As pranchas originais são referências de composição em tela larga. A leitura em retrato considera a adaptação móvel aprovada.

| Estado | Conceito | 1774 × 887 | 390 × 844 emulado |
| --- | --- | --- | --- |
| Branco · repouso | [Prancha](conceitos/editorial-branco-repouso.png) | [Desktop](evidencias/validacao-conjunta/1774-branco-repouso.png) | [Móvel](evidencias/validacao-conjunta/390-branco-repouso.png) |
| Branco · ativo | [Prancha](conceitos/editorial-branco-ativo.png) | [Desktop](evidencias/validacao-conjunta/1774-branco-ativo.png) | [Móvel](evidencias/validacao-conjunta/390-branco-ativo.png) |
| Jade · repouso | [Prancha](conceitos/editorial-jade-repouso.png) | [Desktop](evidencias/validacao-conjunta/1774-jade-repouso.png) | [Móvel](evidencias/validacao-conjunta/390-jade-repouso.png) |
| Jade · ativo | [Prancha](conceitos/editorial-jade-ativo.png) | [Desktop](evidencias/validacao-conjunta/1774-jade-ativo.png) | [Móvel](evidencias/validacao-conjunta/390-jade-ativo.png) |

- **Repouso.** Ambos os fundos preservam o espaço livre à direita no desktop e o artigo legível em retrato. A versão atual usa o V acima do título, o link Ver projeto, três atalhos ilustrados e a identificação do tema de destino. As pranchas anteriores ainda mostram marca lateral, seis comandos e ícone de tema isolado.
- **Cena ativa.** Peixes, sombras e luz passam sobre o texto. Nas amostras, o cardume aparece mais alinhado e a iluminação mais suave que nas pranchas. As posições mudam com o nado. Em 390 px, carpas e folhas ocupam proporcionalmente mais espaço e podem ocultar temporariamente palavras ou parte do seletor. A pausa pode conservar essa sobreposição. Encerrar devolve a leitura estática.
- **Fluxo integrado.** Em ambas as larguras e temas, o cabeçalho manteve a posição. A troca de tema e a interação com o texto não alimentaram os peixes. Abrir o case local em nova aba durante a pausa conservou a URL original, o tempo e os dados de desenho dos 49 peixes. Ao retomar, um clique ou toque em área livre entregou cinco grãos. Encerrar removeu o canvas e restaurou a página. O destino do case ainda depende do servidor local.

## Desempenho da página

Rodamos `python tools/medir_refracao.py` em série antes das regressões funcionais. Intel Iris Xe, ANGLE Direct3D 11, DPR 1. Cada configuração teve 3 s de aquecimento e 30 s de amostragem, semente inicial 19, duas agitações e duas alimentações pelo teclado. A medição de 390 × 844 usa janela estreita de desktop. O fluxo com toque emulado foi verificado separadamente.

| Janela | Tema | Dados brutos | Desenhos/s | Média (ms) | p95 (ms) | Máximo (ms) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 1000 × 700 | Branco | [capture](evidencias/validacao-conjunta/1000-claro-capture.json) | 60,00 | 16,67 | 17,6 | 20,9 |
| 1000 × 700 | Branco | [overlay](evidencias/validacao-conjunta/1000-claro-overlay.json) | 60,00 | 16,67 | 17,9 | 19,6 |
| 1000 × 700 | Jade | [capture](evidencias/validacao-conjunta/1000-jade-capture.json) | 60,00 | 16,67 | 17,3 | 21,9 |
| 1000 × 700 | Jade | [overlay](evidencias/validacao-conjunta/1000-jade-overlay.json) | 60,00 | 16,67 | 17,3 | 19,4 |
| 390 × 844 | Branco | [capture](evidencias/validacao-conjunta/390-claro-capture.json) | 60,00 | 16,67 | 17,2 | 31,6 |
| 390 × 844 | Branco | [overlay](evidencias/validacao-conjunta/390-claro-overlay.json) | 60,00 | 16,67 | 17,3 | 31,9 |
| 390 × 844 | Jade | [capture](evidencias/validacao-conjunta/390-jade-capture.json) | 59,96 | 16,68 | 17,4 | 33,3 |
| 390 × 844 | Jade | [overlay](evidencias/validacao-conjunta/390-jade-overlay.json) | 59,96 | 16,68 | 17,2 | 32,6 |

O p95 indica o intervalo que abrange 95% das amostras de cada série. Nenhum intervalo ultrapassou 50 ms. As oito séries terminaram sem erro WebGL registrado. Os números representam retornos da rotina de desenho. Não medem os quadros exibidos pelo monitor, consumo de GPU, memória ou cadência de celulares reais. Uma amostra por configuração é insuficiente para afirmar superioridade de um modo.

## Regressões

Os [comandos de reprodução](../README.md#desenvolvimento-e-validação) usam Python e Playwright. Resultados desta execução na revisão indicada acima.

| Ensaios em `tools/` | Resultado observado |
| --- | --- |
| `conjunta.py`, `editorial.py` | Quatro fluxos completos no Chrome. Interface estática sem motor antes da ativação. Destino real do link conferido no teste conjunto. |
| `populacao.py`, `ondas.py`, `agua_editorial.py` | 49 IDs preservados em três inícios. Passaram as comparações de desenhos dos peixes, água isolada e troca de tema com alimentação e impacto. A luz variou sobre o texto nos dois temas. |
| `destino_alimento.py`, `reacoes.py` | Bordas com 59 de 60 grãos ingeridos e cantos com 177 de 180. Os quatro restantes expiraram. Nenhuma saída. Na referência interna, 132 de 135 ingeridos. Zero mordidas simultâneas ao susto em 24 casos. |
| `controles.py`, `imersao.py`, `sobreposicao.py` | Seleção, cancelamento, arraste, clique mantido, toque emulado e pausa preservada ao reiniciar. Um clique após reinício soltou uma única porção. |
| `refracao.py`, `validar_temas.py` | Troca de tema em movimento e pausa. Overlay em falhas simuladas de captura, inclusive durante a pausa. Alternativa estática sem WebGL2. |
| `acessibilidade.py` | Zoom do Chrome em 200%, foco, contraste estático e rolagem por toque emulado. Mínimos de texto em repouso de 7,46:1 no branco e 9,72:1 no Jade. |
| `python -O tools/adaptar.py --check` | A cópia adaptada corresponde ao gerador e a revisão original foi verificada. |
| `compatibilidade_refracao.py` | Chrome 159.0.8154.110 e Edge 159.0.4402.72 usaram captura. Firefox 162.0 do Playwright usou Overlay. Nos dois temas passaram seleção, navegação interceptada, pausa, restauração da rolagem e encerramento. |
| `abas.py --temas` | Em abas reais do Chrome, a cena em movimento suspendeu e retomou ao voltar. A pausa manual sobreviveu à troca de aba e tema. |

## Pendências

Nenhuma falha funcional reproduzida nesta matriz. Continuam sem validação Safari, celular físico, leitor de tela real, sessões prolongadas e consumo de memória gráfica. Conferir especialmente a leitura e o seletor durante a sobreposição em retrato. O seletor depende de largura, ponteiro e hover informados pelo navegador. Em telas de toque acima de 1024 px, o guia de teclado pode deixar usuários sem teclado sem acesso à ativação. O endereço local do case precisa ser substituído para publicação. A Etapa 5 não foi iniciada.
