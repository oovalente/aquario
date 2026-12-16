# Etapa 1 — Relatório de integração

16/12/2026 · Aquário `3b6f2d4` · [origem e adaptações](../../vendor/underwater/ORIGIN.md) · [protocolo](../prova-integracao.md)

A prova indica que é viável manter o motor em overlay dentro de um iframe de mesma origem, com extensões locais de pausa e alimentação. O documento isolado contém os ouvintes globais. O adaptador desativa a transição de saída dentro do iframe para executar a limpeza antes de removê-lo. Um contêiner direto exigiria adaptar o canvas fixo e eventos globais. A comparação com esse caminho foi por leitura do código.

## Medição inicial

Windows 11 build 26300, Intel Iris Xe via ANGLE D3D11, Chrome 159.0.8154.59 sem janela, Playwright Python 1.66.0. Uma execução por versão em documento isolado de 800 × 500, DPR 1, cinco peixes aleatórios, interação ligada, sem entradas. Aquecimento de 3 s e 30 s de amostragem de requestAnimationFrame. As capturas são do motor sobre fundo branco, sem a interface.

| Motor | FPS aproximados | Média | P95 | Evidência |
| --- | ---: | ---: | ---: | --- |
| Original | 60,00 | 16,67 ms | 16,80 ms | [Intervalos a partir dos instantes](original.json) e [captura](original.png) |
| Adaptado | 60,00 | 16,67 ms | 16,90 ms | [Instantes](adaptado.json) e [captura](adaptado.png) |

A cadência de callbacks não mede o custo da GPU nem garante apresentação de cada quadro. Uma amostra por versão com posições aleatórias não permite atribuir diferenças à adaptação nem extrapolar para a V1.

## Verificações na página

- Dez ciclos com uma cena por vez. O botão de início ficou indisponível durante a execução. Depois de encerrar e solicitar coleta de lixo, o Chrome indicou um documento e 33 ouvintes nos ciclos 1, 5 e 10. Heap JavaScript de 2.418.376, 2.441.468 e 2.449.656 bytes. Pequeno crescimento a acompanhar em sessões longas. A rotina de destruição apaga recursos WebGL e solicita perda de contexto quando disponível. Não medimos memória de vídeo.
- Pausa manual com onda e comida. Capturas da área idênticas após 10 s, inclusive com visibilidade simulada. Nenhuma nova chamada a drawArrays monitorada durante a espera. Desenho retomado ao continuar.
- Com sondas temporárias de teste, pressão por 650 ms e Enter no botão geraram cinco grãos cada. Seis foram consumidos e a lista esvaziou. Com gestos desligados só o botão gerou comida. As chamadas de rastro em 3 s foram 269 com interação e zero sem ela. Manter interação ligada por padrão. O botão de onda atingiu o centro nas duas larguras testadas.
- Falha simulada de criação de contexto e perda via WEBGL_lose_context removeram a cena e permitiram tentar novamente. O link interno permaneceu operável. A página inicia estática e depende de ativação explícita.

## Limites e próximos testes

A captura original confirma uma carpa, um Blue Tang e três sardinhas. O total público passa pela distribuição interna em populate. A aparência futura exigirá estudar separadamente o fundo HTML, a tonalidade do shader e os controles de luz em set. Nenhum perfil ou tema novo foi criado.

Na primeira rodada, a visibilidade foi simulada. O Firefox do Playwright não estava instalado.

## Etapa 1.1 — Estabilização em 16/12/2026

Os resultados anteriores permanecem como referência histórica. Os [comandos de reprodução](../../README.md#desenvolvimento-e-validação) incluem os seguintes testes no Chrome do mesmo ambiente.

- **P01** — Com onda e alimento ativos, a largura passou de 1000 para 700 e 820 px em pausa. As duas texturas continuaram válidas, sem cópia durante a espera. Na retomada ocorreram duas transferências WebGL e a liberação das texturas antigas. A regressão detectou um conflito de leitura e desenho da textura de sombras. A adaptação agora desfaz o vínculo após redimensionar e o teste passou sem erro WebGL. A reamostragem por vizinho mais próximo pode perder detalhes. A imagem pausada acompanha as dimensões CSS.
- **P02** — Uma exceção induzida após a destruição do motor deixou a página sem iframe, com mensagem e início disponível. Novo início e encerramento passaram.
- **P03** — Duas abas reais em um perfil temporário do Chrome no Windows. Durante a alimentação, a cena suspendeu ao ocultar e voltou à execução. A segunda troca manteve a pausa manual. O teste confere estados e não mede deslocamentos quadro a quadro.
- **P04** — A regeneração temporária com Python otimizado coincidiu byte a byte com a adaptação versionada. SHA-256 `a4331adaed1bebffa7c26c134dcc5e51bff87b9252fde03d0f1ccf8ff25e11a8`. O original permanece intacto.
- **P05** — Uma nova medição gerou PNG e JSON em pasta exclusiva de resultados locais. Evidências históricas intactas. A imagem estática independente tem o mesmo SHA-256 da captura original.
- **P06** — Duas rodadas de 50 ciclos. A última, após corrigir o conflito de textura, manteve um documento e 33 ouvintes nos cinco pontos de coleta. O teste de gestos também confirmou alimentação e ondas nas duas larguras durante a estabilização.

| Ciclo | Heap JavaScript após coleta (bytes) |
| ---: | ---: |
| 1 | 2.421.440 |
| 5 | 2.441.796 |
| 10 | 2.447.872 |
| 25 | 2.480.548 |
| 50 | 2.500.836 |

**P07** — Relatório, instruções, decisão D-15, registro de origem e continuidade atualizados. O acréscimo de 79.396 bytes pede observação em sessões prolongadas. Ainda faltam memória gráfica, toque e rolagem em celular real e outro motor de navegador.
