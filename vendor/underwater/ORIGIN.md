# Underwater — Shu Ding

Distribuição de [lib/underwater/underwater.js](https://github.com/shuding/shud.in/blob/d664544942c534e7f50852b19e2047fa9b9ce323/lib/underwater/underwater.js) incorporada em 16/12/2026 via API de conteúdo do GitHub.

- Revisão `d664544942c534e7f50852b19e2047fa9b9ce323`
- Blob Git `942246c2bca04489c66b5901a7be14747f1510c0`
- SHA-256 `138d1c60dca40ccda65ac70e41c196ba8508de8ea99393a4d6c0de4de17e7766`

`original/underwater.js` preserva todos os bytes e comentários recebidos. Não foi encontrado aviso explícito de licença no arquivo. Ver [autorização e autoria](../../REFERENCES.md).

## Extensões locais da Etapa 1

O [gerador](../../tools/adaptar.py) confere a revisão por SHA-256 e escreve apenas `adaptado/underwater.js`. Em uma atualização, revisar todos os pontos de inserção e repetir as medições antes de substituir a base.

- Em `uQ`, o relógio local desconta pausas também dos prazos das gotas. A pausa cancela o próximo quadro, interrompe o gesto ativo e ignora novas entradas. A retomada redefine o instante anterior sem recriar a simulação. A prova usa apenas overlay.
- O método local `feed(x,y)` chama a mesma rotina interna `L` do gesto prolongado com cinco grãos e reinicia o contador de alimentação recente.
- Na Etapa 1.1, a pausa adia a atualização da grade até a retomada. No redimensionamento, a extensão de `resize` copia as duas texturas da simulação para as novas dimensões por vizinho mais próximo e libera as anteriores. A rotina de observação ajusta coordenadas de grãos e perturbações pendentes.

Ver [comparação e limites](../../docs/evidencias/etapa-01.md). A interface, o isolamento e os testes são trabalho do Aquário.

## Etapa 2.1 — População

O gerador acrescenta uma opção de população explícita à inicialização e a `populate`. Cada registro usa `spawn` do motor e recebe identificador, comprimento, posição inicial, direção, semente visual e variante de nadadeiras. A semente aleatória do movimento fica separada. A capacidade gráfica acompanha o tamanho da lista. A distribuição numérica anterior permanece disponível. Ver [validação](../../docs/carpas-e-cardumes.md).

## Etapa 2.2.2 — Anatomia

O gerador incorpora [anatomy.glsl](../../src/fish/anatomy.glsl), de autoria do Aquário, ao código compartilhado pelos shaders de vértices e fragmentos. Estende Sp com posição dos ombros, fim do afunilamento e abertura peitoral. O campo iC.w recebe duas vezes o índice anatômico mais o indicador de nadadeiras longas. O perfil zero usa a forma de referência. As funções originais de pigmentação e nado permanecem sem alterações.

## Etapa 2.2.3 — Pigmentação

O gerador insere [pigment.glsl](../../src/fish/pigment.glsl), de autoria do Aquário, no cálculo de cor das carpas. O atributo iC.w soma 16 vezes o índice do pigmento ao valor anterior. Os quatro bits inferiores conservam anatomia e nadadeiras. O índice zero usa a pigmentação original, 1 seleciona Kohaku e 2 seleciona Tancho. O modelo de escamas, a iluminação e o movimento continuam a cargo do motor.

## Etapa 2.2.4 — Sanke

O Aquário acrescenta o índice de pigmentação 3 em pigment.glsl e no gerador. O desenho da Sanke combina placas vermelhas e acentos pretos independentes. A mistura do preto ocorre após o tratamento das escamas. A distribuição original permanece intacta.

## Etapa 2.2.5 — Ogon dourada

O índice 4 seleciona o material [ogon.glsl](../../src/fish/ogon.glsl) do Aquário. O gerador acrescenta o tom dourado das nadadeiras e o material usa as bordas, o relevo e o modelo de iluminação de Shu Ding. O perfil platinado continua no caminho de referência.

## Etapa 2.2.6 — Butterfly platinada

O gerador incorpora [veil.glsl](../../src/fish/veil.glsl) e [platinum.glsl](../../src/fish/platinum.glsl), de autoria do Aquário. O bit 128 de iC.w ativa a nova cobertura das nadadeiras longas. Os bits 4 a 6 selecionam o pigmento, com índice 5 para platina. A malha recebe espaço lateral para as peitorais. A membrana e sua sombra compartilham o contorno. O motor original fornece a coluna, as fases do movimento e a iluminação.

## Etapa 2.2.7 — Harmonização

O gerador incorpora [harmony.glsl](../../src/fish/harmony.glsl), de autoria do Aquário, ao acabamento das carpas com pigmento explícito. A ferramenta de captura desativa o ajuste somente na resposta de teste das séries antigas. O original permanece intacto.

## Etapa 2.3.2 — Susto

O gerador incorpora [fright.js](../../src/fish/fright.js), de autoria do Aquário, às carpas identificadas. Adapta a leitura da velocidade do ponteiro, a virada, a flexão e a profundidade. Mantém a recuperação de velocidade e o intervalo entre arrancadas de Shu Ding. O original permanece intacto.

## Etapa 2.3.3 — Alimentação

O gerador incorpora [feeding.js](../../src/fish/feeding.js), de autoria do Aquário, para distribuir grãos e regular a aproximação das carpas identificadas. Adapta a profundidade durante a busca e o alcance e a velocidade da sucção no simulador. Preserva a gestão dos grãos e o consumo de Shu Ding. O original permanece intacto.

## Etapa 2.3.4 — Prioridade da fuga

O Aquário compartilha a detecção de ameaça de [fright.js](../../src/fish/fright.js) com [feeding.js](../../src/fish/feeding.js). O gerador passa ponteiro e impactos ao seletor antes da mordida. O motor original permanece intacto.

## Etapas 3.1-B e C — Água clara

O gerador incorpora [clear.glsl](../../src/water/clear.glsl), de autoria do Aquário, à composição overlay. A opção clearWater é desativada por padrão e habilitada no lago. O ajuste reutiliza inclinação, iluminação e cintilação de Shu Ding. Não altera a simulação nem o original.

## Etapa 3.2 — Iluminação

O gerador incorpora [lighting.glsl](../../src/fish/lighting.glsl), de autoria do Aquário, ao desenho dos peixes. O ajuste de penumbra em [clear.glsl](../../src/water/clear.glsl) usa a sombra existente. Preservados o original, as regras de movimento e a simulação da superfície.

## Etapa 3.3 — Jade profundo

O gerador do Aquário seleciona na criação da cena a composição de água de `src/water/jade.glsl` e a iluminação complementar de `src/fish/jade.glsl`. Ambas usam os dados de superfície, peixes e sombras do motor de Shu Ding. A simulação e a cópia original permanecem intactas.

## Etapa 3.4 — Troca de tema

`tools/adaptar.py` acrescenta `setJade` à cena adaptada. O motor guarda os dois pares de programas gráficos em `progs`, incluindo ambos na limpeza original. Para redesenhar na pausa, reutiliza os dados e contagens do quadro anterior com intervalo zero e suspende o consumo de perturbações. A cópia original não foi alterada.

## Etapa 4.3.1 — Sobreposição editorial

O gerador seleciona `src/water/editorial.glsl` com a opção `editorial` em modo overlay. Reutiliza as texturas de animais e plantas e o fator de sombra de Shu Ding. A página fornece o fundo nos dois temas. Ao alternar, reapresenta o último quadro sem avanço de tempo nem consumo de perturbações. A simulação, os modelos de peixe e a cópia original permanecem intactos.

## Etapa 4.3.2 — Luz da superfície sobre a página

O trecho local `src/water/editorial.glsl` combina inclinação, cáusticas e reflexos do motor de Shu Ding com a camada transparente de 4.3.1. A alteração se limita à composição editorial. O gerador reproduz a cópia adaptada. A simulação e a cópia original permanecem intactas.

## Etapa 4.3.3-C — Captura editorial

A captura HTML-in-Canvas, a refração e a dispersão vêm do motor original. O gerador local adapta a composição da textura em `src/water/editorial.glsl`, o primeiro desenho, o tratamento de erros, a pausa, a entrada e a restauração síncrona. A seleção entre captura e Overlay pertence a `src/engine-adapter.mjs`. A distribuição original permanece intacta.

## Etapa 4.4 — Distribuição e reinício

O gerador local limita a distribuição e a deriva dos grãos ao lago e desenha o quadro inicial do Overlay quando o reinício ocorre em pausa. A lógica de atalhos e gestos permanece no projeto. A cópia original, a simulação de peixes e os parâmetros de refração não foram modificados.
