# P3.3 — Vídeos do Aquário

A [galeria de revisão](index.html) abre com a refração para facilitar a avaliação. A capa ilustrativa do portfólio permanece intacta. Para o case, a ordem sugerida acompanha os capítulos.

| Capítulo | Gravação | Duração | Enquadramento |
| --- | --- | --- | --- |
| 1 · Contexto | [V01 · Aquário](v01-aquario.mp4) | 10,33 s | Página inteira, 1440 × 810. Após um segundo em repouso, W inicia a cena. Um clique solta comida e T muda o tema sem interromper o nado. |
| 2 · Motor | [V02 · Alimentação](v02-alimentacao.mp4) | 7,53 s | Jade, 768 × 432 a partir de (582, 194). O clique em (1030, 420) deixa espaço para observar a mudança de rumo das carpas. |
| 3 · HTML-in-Canvas | [V03 · Refração](v03-refracao.mp4) | 7,12 s | Branco, 720 × 288 a partir de (118, 10). Após o diagrama I03, acompanhar o início do primeiro parágrafo e depois a direita do segundo. |

## Registro técnico de 21/12/2026

Aquário local na revisão f1d76f1, Chrome 159.0.8154.110, janela de 1440 × 810, escala 1. Playwright acionou os comandos da aplicação. Em todos os vídeos foi verificada a presença de `canvas #editorial` com a cena ativa. Para V03, o ponteiro percorreu 172 px à direita e 10 px para baixo a partir de (200, 127) e (540, 198), com 2,7 s de espera após cada gesto.

Quadros obtidos pelo Chrome DevTools Protocol com JPEG de qualidade 96. FFmpeg via imageio-ffmpeg temporário, H.264, CRF 17, yuv420p, faststart, sem áudio. Saída a 60 quadros por segundo com repetição conforme os tempos de captura, inclusive durante o repouso. Essa cadência é de exportação e não mede o desempenho do motor. Recortes fixos, velocidade real e refração original.

FFmpeg decodificou os três arquivos completos sem erros. O Chrome iniciou a reprodução de cada vídeo em colunas de 780 e 308 px, sem transbordamento horizontal. A galeria usa controles nativos, descrição textual e início manual. A verificação móvel foi em janela estreita no desktop. Para examinar letras em telas pequenas, preferir tela cheia em paisagem.
