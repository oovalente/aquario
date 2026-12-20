# 4.3.3-E — Compatibilidade e desempenho da refração

Em 20/12/2026, validamos os dois temas no Windows 11. O resultado vale para estas versões executadas pelo Playwright em modo sem janela. Os comandos estão no [README](../README.md#desenvolvimento-e-validação).

| Navegador | Caminho automático | Branco | Jade |
| --- | --- | --- | --- |
| [chrome 159.0.8154.110](evidencias/validacao-refracao/chrome.json) | capture | [Ver](evidencias/validacao-refracao/chrome-claro.png) | [Ver](evidencias/validacao-refracao/chrome-jade.png) |
| [msedge 159.0.4402.72](evidencias/validacao-refracao/msedge.json) | capture | [Ver](evidencias/validacao-refracao/msedge-claro.png) | [Ver](evidencias/validacao-refracao/msedge-jade.png) |
| [firefox 162.0](evidencias/validacao-refracao/firefox.json) | overlay | [Ver](evidencias/validacao-refracao/firefox-claro.png) | [Ver](evidencias/validacao-refracao/firefox-jade.png) |

A página abriu em repouso. Conferimos alinhamento do cabeçalho, seleção, clique no link com navegação interceptada, pausa, troca de tema, retomada e encerramento em 1000 × 700. Em 320 × 400 verificamos o retorno à posição de leitura após um segundo ciclo.

No Firefox, encerrar com W disparava `webglcontextlost` durante a remoção do iframe. O aviso indevido aumentava a altura da página e a posição final variava cerca de 69 px no ciclo seguinte. Agora desconectamos o observador e o ouvinte antes da remoção voluntária. O teste repetido terminou sem aviso e com diferença inferior a 2 px. Forçar a perda pelo WebGL com o lago ativo ainda exibiu o aviso e removeu o iframe.

No Chrome também passaram `refracao.py`, `validar_temas.py`, `sobreposicao.py` e a verificação do gerador. A ausência da API e os erros de captura simulados acionaram o Overlay. Sem WebGL2, permaneceu a página estática.

## Cadência do desenho no Chrome

Intel Iris Xe, ANGLE Direct3D 11, DPR 1, 49 peixes, mesma semente inicial. Uma execução por configuração em série, 3 s de aquecimento e 30 s de amostra. Agitação aos 3 e 18 s e alimentação aos 10 e 25 s. Medição anterior ao ajuste de encerramento, que só atua ao desmontar o iframe. Os links levam aos intervalos brutos em milissegundos.

| Janela | Tema | Caminho | Desenhos/s | Média (ms) | p95 (ms) | Máximo (ms) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 1000 × 700 | Branco | [capture](evidencias/validacao-refracao/1000-claro-capture.json) | 59.99 | 16.67 | 17.3 | 29.0 |
| 1000 × 700 | Branco | [overlay](evidencias/validacao-refracao/1000-claro-overlay.json) | 60.00 | 16.67 | 17.3 | 24.6 |
| 1000 × 700 | Jade | [capture](evidencias/validacao-refracao/1000-jade-capture.json) | 60.00 | 16.67 | 17.3 | 29.8 |
| 1000 × 700 | Jade | [overlay](evidencias/validacao-refracao/1000-jade-overlay.json) | 60.00 | 16.67 | 17.3 | 28.9 |
| 390 × 844 | Branco | [capture](evidencias/validacao-refracao/390-claro-capture.json) | 60.00 | 16.67 | 17.3 | 33.0 |
| 390 × 844 | Branco | [overlay](evidencias/validacao-refracao/390-claro-overlay.json) | 60.00 | 16.67 | 17.4 | 24.0 |
| 390 × 844 | Jade | [capture](evidencias/validacao-refracao/390-jade-capture.json) | 59.96 | 16.68 | 17.4 | 32.7 |
| 390 × 844 | Jade | [overlay](evidencias/validacao-refracao/390-jade-overlay.json) | 59.99 | 16.67 | 17.4 | 28.3 |

Em 95% dos intervalos, o motor levou até 17,4 ms entre retornos de desenho. Nenhum intervalo passou de 50 ms. Não houve queda relevante de cadência na captura nesta amostra. O teste não mede apresentação efetiva no monitor, tempo de GPU, energia ou memória. A janela estreita simula uma resolução no computador. Safari, aparelhos físicos e sessões prolongadas permanecem sem validação.
