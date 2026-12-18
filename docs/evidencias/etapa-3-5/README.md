# Água, iluminação e temas — Etapa 3.5

Validação local de 17/12/2026 sobre a revisão `527fd85`. Sem mudanças na aplicação ou no motor.

## Comparação visual

| Cenário | Branco liso | Jade profundo |
| --- | --- | --- |
| Água calma, quadro 24 | [Claro](1000-claro-calma.png) | [Jade](1000-jade-calma.png) |
| Impacto, quadro 75 | [Claro](1000-claro-onda.png) | [Jade](1000-jade-onda.png) |
| Mesmo instante pausado com comida | [Claro](pausa-claro.png) | [Jade](pausa-jade.png) |

No branco, as sombras separam a Tancho do fundo e os véus da Butterfly ficam mais sutis nas pontas. No Jade, o véu ganha contraste. Alguns prateados ficam menos distintos quando passam pelas cristas brilhantes. Conferir esses dois pontos em movimento com o usuário.

Em 1000 × 600, a mediana dos pixels claros e neutros foi 246,3 em 255 em calma e no impacto. A fração de branco puro nessa seleção passou de 0,20% para 1,19%. No Jade em calma, a mediana RGB central foi (15, 83, 73) e a das bordas foi (7, 50, 42). O centro permaneceu mais luminoso no canal verde nas oito amostras. No branco, frente a 3.2, a calma coincidiu e a diferença máxima em movimento foi de um nível por canal, em até 96 pixels na horizontal e 78 na vertical.

## Desempenho local

Windows 11 build 26300, Intel Core i7-1360P, Intel Iris Xe via ANGLE D3D11, Chrome 159.0.8154.60 via Playwright, DPR 1. Executamos `python tools/medir_populacoes.py --temas` separadamente das regressões, com 49 peixes, semente 19 e 3 s de aquecimento. Cada link contém os tempos brutos da respectiva execução.

| Tema | Janela | FPS | Média (ms) | P95 (ms) | Máximo (ms) |
| --- | --- | ---: | ---: | ---: | ---: |
| Branco | [1000 × 700](1000-49-claro.json) | 60,0 | 16,67 | 16,9 | 17,3 |
| Jade | [1000 × 700](1000-49-jade.json) | 60,0 | 16,67 | 16,8 | 18,1 |
| Branco | [390 × 844](390-49-claro.json) | 60,0 | 16,67 | 16,8 | 17,6 |
| Jade | [390 × 844](390-49-jade.json) | 60,0 | 16,67 | 16,9 | 18,0 |

Cada execução registrou 1.800 intervalos de `requestAnimationFrame` em 30 s. P95 é o limite observado para 95% dos intervalos. Nenhum excedeu 25 ms. A meta de 60 FPS foi atingida neste desktop. Uma execução por condição não permite classificar um tema como mais rápido. A medição cobre a cadência do navegador em tema fixo. Faltam latência da troca, custo de GPU, sessões longas e a meta de 30 FPS em celular físico.

## Continuidade e regressões

Com o servidor local na porta 8765, executar os scripts de `tools/` com Python, conforme o [README](../../../README.md).

- `validar_temas.py` comparou no mesmo instante os 49 IDs, posições, orientações, velocidades, fases, susto, relógio, comida, perturbações e todos os valores da textura ativa de ondas lida do WebGL. As quatro trocas conservaram os dados, com cinco grãos no nado e dez na pausa. Com WebGL2 bloqueado, ambas as páginas removeram a cena e permitiram trocar a imagem estática.
- `abas.py --temas` acionou a troca por script enquanto outra aba real estava em primeiro plano. A cena retomou em Jade ao voltar. Na segunda passagem, permaneceu pausada em branco.
- `ondas.py` comparou o nado com 9954d1f em 1000 × 600 e 390 × 844. Os dados de desenho de peixes e grãos coincidiram nos quadros 24, 48, 75 e 240 após estímulos e alternâncias.
- `verificar.py` completou 50 ciclos no laboratório, com um documento e 33 ouvintes nas cinco amostras após coleta de lixo. O uso de memória JavaScript passou de 2.440.236 para 2.529.732 bytes. O ensaio não mede memória gráfica. Passaram também `regressao.py`, `gestos.py` e `python -O tools/adaptar.py --check`.
- Passaram `anatomia.py`, `harmonia.py`, `populacao.py`, `cardume.py`, `tangs.py`, `susto.py`, `alimentacao.py`, `reacoes.py` e `destino_alimento.py`. Dos 135 grãos de referência, 132 foram consumidos e três expiraram. Nas bordas, 43 foram consumidos e 17 saíram, repetindo o [resultado da Etapa 2](../etapa-2.5-a.md). Nenhum grão ficou pendente.
- `imersao.py` passou nas duas páginas com mouse e toque emulado, redimensionamento, pausa, retorno e reinício. A captura inicial incluiu uma diferença de até 44 níveis na região do rodapé. Ocultar o rodapé na captura ainda deixou até dez níveis. Ao desativar o realce transitório de toque do Chrome somente na página de teste, a volta ao tema anterior diferiu em até um nível por canal nos quatro casos. Mantivemos a tolerância original. Não observamos resíduo verde no branco.

## Pendências

Avaliar os véus e os prateados em movimento, medir e testar o toque em celular real e repetir em outro motor de navegador. O comportamento dos grãos na borda permanece em acompanhamento. A Etapa 4 não foi iniciada.
