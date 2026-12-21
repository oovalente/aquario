# P3.5 — Revisão editorial dos recursos visuais

Revisão local de 21/12/2026. A seleção abaixo organiza o material por função. A capa continua no portfólio. As galerias guardam as imagens, os textos alternativos e as descrições dos vídeos.

## Seleção e legendas propostas

| Capítulo | Recurso | Legenda | Motivo |
|---|---|---|---|
| 1 | C01 · capa | Aquário | A ilustração identifica o projeto antes de mostrar a aplicação. |
| 1 | [V01 · visão geral](../p3-3/v01-aquario.mp4) | Ao iniciar o Aquário, a página vira o fundo do lago. A troca de tema preserva o nado. | Mostra o que o visitante controla. |
| 2 | [I01 · motor](../p3-2/index.html#motor) | No underwater.js de Shu Ding, o movimento dos peixes alimenta a simulação da água. | Atribui o motor e conecta nado, superfície e luz. |
| 2 | [I02 · Kohaku](../p3-1/index.html) | Acompanhei a curva da coluna da cabeça até a cauda. | O mesmo peixe em duas poses permite observar a flexão. |
| 2 | [V02 · alimentação](../p3-3/v02-alimentacao.mp4) | As carpas mudam de rumo quando os grãos caem na água. | A sequência mostra a resposta ao alimento no Jade. |
| 3 | [I03 · HTML-in-Canvas](../p3-2/index.html#html) | A água desloca a leitura da imagem da página. O texto no HTML permanece igual. | O esquema exagera a curva para explicar a leitura da textura. |
| 3 | [V03 · refração](../p3-3/v03-refracao.mp4) | Duas ondas atravessam as letras e as linhas voltam ao lugar. | É a demonstração principal, em velocidade real. |
| 3 | [I04 · comparação](../p3-4/index.html) | Mesma onda, mesmo instante. No Overlay, as linhas permanecem retas. Com a captura, as letras acompanham a água. | Os pares sincronizados isolam a diferença entre os modos. |
| 4 | [I05 · conceitos](../p3-1/index.html) | Explorei com IA o marfim e o Jade profundo. Para a versão clara, escolhi o branco liso. | Distingue os estudos da interface atual. |
| 4 | I06 · Butterfly | Da prancha criada com IA à simulação, procurei preservar a transparência das nadadeiras. | Os dois fundos revelam o contorno dos véus. |
| 4 | I07 · carpas | Cinco modelos visuais dão origem às oito carpas do lago. | A pose comum destaca pigmentação e proporções. |
| 4 | [I08 · processo](../p3-2/index.html#ia) | Usei IA no estudo, na implementação e nos testes. Comparei as versões e decidi quais ajustes manter. | Mostra a divisão de responsabilidades durante o desenvolvimento. |
| 5 | I09 · desktop | Os peixes atravessam o texto e a lista de atalhos. | O quadro inteiro registra a escala da cena. |
| 5 | I10 · retrato | Em uma tela emulada de 390 px, o seletor de ações reúne os controles de toque. | Explicita a emulação e a maior sobreposição no celular. |
| 6 | [Créditos](../../../REFERENCES.md) | Motor underwater.js e referência de integração com HTML-in-Canvas por Shu Ding. | Manter a atribuição textual e o acesso às fontes. |

Os recortes de calibração de P3.1 ficam como reserva. Mostram instantes diferentes com captura ativa. I04 é o par adequado para comparar modos. As provas PNG de P3.1 e P3.2 servem para conferência e não precisam repetir as galerias.

## Alternativas textuais

- C01, quando informativa — “Peixe laranja com duas faixas brancas entre plantas azuladas e bolhas em um aquário ilustrado.” Se a capa for decorativa junto ao título no mesmo link, usar `alt=""` para evitar repetir o nome.
- [Imagens](../p3-1/index.html) e [comparador](../p3-4/index.html) — os 24 usos têm descrições próprias. A legenda identifica o contexto e o texto alternativo descreve a diferença visível.
- [Diagramas](../p3-2/index.html) — preservar as listas em HTML. Os desenhos decorativos estão ocultos da árvore de acessibilidade. Se um PNG circular sozinho, usar as alternativas abaixo e fornecer o texto completo da lista junto à imagem.
- [Vídeos](../p3-3/index.html) — sem áudio. As descrições visíveis associadas por `aria-describedby` narram as ações. A indicação de segundos é aproximada. Preservar controles e início manual.

| PNG de referência | Alternativa curta para ambas as larguras |
|---|---|
| I01 | A carpa segue o alimento, o nado gera ondas e o WebGL2 combina os peixes com a luz e as sombras. |
| I03 | A palavra Aquário aparece na página, na grade da textura e curvada pela onda. No Overlay, o texto permanece alinhado. |
| I08 | A direção visual orienta o trabalho com ChatGPT e Codex. A comparação das versões no navegador guia a revisão humana. |

## Conferência

Chrome local em 780 e 308 px. As quatro galerias abriram sem transbordamento da página. As áreas de detalhe têm rolagem interna. As imagens carregaram e os textos alternativos diferem das legendas. As seis provas dos diagramas coincidiram pixel a pixel com as renderizações da fonte HTML. A tecla Tab e as setas alternaram os dois modos de I04. Os três MP4 iniciaram nas duas larguras e foram decodificados integralmente pelo FFmpeg. A revisão visual usou amostras de um quadro por segundo.

Limites da revisão — sem leitor de tela ou aparelho físico. Os três MP4 somam 15,9 MB e os três PNGs conceituais, 6,5 MB. Preservar os originais. Avaliar o peso entregue antes da publicação. Nenhuma alteração no portfólio ou no motor.
