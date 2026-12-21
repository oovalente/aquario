# P3.4 — I04 · Overlay e HTML-in-Canvas

Abra a [galeria](index.html). Selecione Overlay e depois HTML-in-Canvas para alternar os quadros no mesmo lugar. A opção Ambos empilha os pares. Em telas estreitas, a janela começa no centro da onda e a rolagem horizontal move as quatro imagens em conjunto.

| Tema | Página sob o canvas | Página como textura |
| --- | --- | --- |
| Branco | [Overlay](branco-overlay.png) | [HTML-in-Canvas](branco-capture.png) |
| Jade profundo | [Overlay](jade-overlay.png) | [HTML-in-Canvas](jade-capture.png) |

No capítulo 3, o vídeo V03 mostra o movimento. I04 congela um instante com o mesmo recorte de 720 × 288 px a partir de (118, 10) na janela de 1440 × 810 px. A onda atravessa “a luz, a água” e “pequenos” em lados opostos. No Overlay as linhas permanecem retas sob os efeitos de luz. Na captura, o motor lê a textura da página em posições deslocadas e as letras se curvam. Também há uma leve suavização do texto fora da onda. O Jade revela o efeito nas bordas claras sobre fundo escuro.

## Reprodução e limites

Com o Aquário em http://127.0.0.1:8765/ e Chrome com suporte à captura experimental, execute na raiz do repositório `python -X utf8 docs/portfolio/p3-4/capturar.py`. O script usa Playwright e substitui os quatro PNGs. A instrumentação ocorre apenas nas respostas do navegador de teste. O motor em disco, os programas gráficos e os parâmetros visuais permanecem intactos.

Em 21/12/2026, Chrome 159.0.8154.110, base 2bd5a6c, escala 1. Semente 123, passo fixo de 1/60 s, impulso do motor em (485, 145) no passo 30 e pausa no 48, aos 0,8 s. Conferidos modo efetivo, presença do editorial no canvas apenas em captura, ausência de erro WebGL na leitura, igualdade dos dados de desenho dos 49 peixes e geometria do segundo parágrafo nos quatro casos. O teste controla a simulação para fins visuais e não mede desempenho.

A galeria carregou os quatro PNGs sem transbordamento da página. Nas larguras úteis de 720 e 308 px no Chrome, as imagens mantiveram as coordenadas ao alternar entre os dois modos individuais. A largura estreita foi simulada em desktop.
