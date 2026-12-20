# P3.2 — Diagramas do case

Abra a [fonte editável em HTML e SVG](index.html) no repositório. Os PNGs são provas estáticas. Prefira o texto vivo na futura integração para preservar a leitura com zoom, a ordem das listas e o ajuste à coluna. Os SVGs são decorativos e compartilham definições no início do documento.

| Capítulo | 780 px | 308 px | Leitura |
| --- | --- | --- | --- |
| 2 | [I01](motor780.png) | [I01](motor308.png) | A trajetória pontilhada indica posições sucessivas da mesma carpa. As ondas e a sombra convergem na composição. |
| 3 | [I03](html780.png) | [I03](html308.png) | A palavra se repete para isolar a mudança na imagem. A grade representa a textura e a seta indica o deslocamento de uma amostra. |
| 4 | [I08](ia780.png) | [I08](ia308.png) | Enquadramento, código e comparação mostram como a direção humana orientou as iterações com IA. |

## O que os desenhos representam

- I01 simplifica o ciclo do [motor adaptado](../../../vendor/underwater/adaptado/underwater.js). A atribuição a Shu Ding segue o [registro de origem](../../../vendor/underwater/ORIGIN.md). A alimentação é um exemplo de [adaptação local](../../../src/fish/feeding.js).
- I03 acompanha o envio da imagem pelo método `texElementSubImage2D` e a leitura da textura no programa de composição. O [adaptador](../../../src/engine-adapter.mjs) seleciona Overlay quando necessário. O deslocamento das letras foi exagerado para fins didáticos. As [capturas reais](../p3-1/README.md) mostram a intensidade aprovada.
- I08 descreve ferramentas usadas durante o desenvolvimento. A decisão sobre a refração aparece nas [comparações de calibração](../../evidencias/calibracao/). O desenho das carpas é ilustrativo.

## Identidade e conferência

Space Grotesk nos títulos, Inter no corpo e IBM Plex Mono nas legendas. O azul organiza o desenho e o laranja destaca o elemento a acompanhar. O fundo branco mantém a prancha independente do tema da página.

Chrome local via Playwright em 20/12/2026. As três fontes carregaram e não houve transbordamento horizontal em 308, 320, 700 e 780 px. As provas foram exportadas a 1×. Para reproduzir, abrir o HTML, aguardar `document.fonts.ready` e capturar os elementos `#motor`, `#html` e `#ia` em cada largura de referência.
