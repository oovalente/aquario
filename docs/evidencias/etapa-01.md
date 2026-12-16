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

Faltam verificação em aparelho de toque, rolagem móvel, ocultação real da aba, análise de saltos na retomada e outro motor de navegador. O Firefox do Playwright não estava instalado. Repetir em sessões longas antes de concluir sobre memória. Não houve publicação nem início da Etapa 2.
