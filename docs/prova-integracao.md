# Etapa 1 — Prova de integração do Aquário

Plano de 16/12/2026. Nenhum arquivo do motor foi incorporado e nenhum teste foi executado. A prova deve mostrar se conseguimos controlar o ciclo de vida do motor em uma página independente e identificar o custo das mudanças necessárias à [V1](requisitos.md).

## 1. Preservar uma referência verificável

1. Usar como candidata a [revisão estudada de underwater.js](https://github.com/shuding/shud.in/blob/d664544942c534e7f50852b19e2047fa9b9ce323/lib/underwater/underwater.js). Confirmar o commit antes da incorporação. Se outra revisão for escolhida, comparar as mudanças e registrar o motivo.
2. Extrair os bytes do arquivo original daquela revisão. Preservar avisos e impedir conversão de finais de linha pelo Git nesse arquivo. Guardar a distribuição intacta em `vendor/underwater/original/underwater.js`. A [declaração de tipos](https://github.com/shuding/shud.in/blob/d664544942c534e7f50852b19e2047fa9b9ce323/lib/underwater/underwater.d.ts) serve para consulta e descreve apenas a parte usada pelo site.
3. Registrar em `vendor/underwater/ORIGIN.md` autor, URL permanente, commit completo, caminho de origem, data, avisos e SHA-256 do arquivo. Comparar essa impressão digital com a da cópia local e a do arquivo recuperado do Git. Seguir o [registro de autoria](../REFERENCES.md).
4. Separar a incorporação original em um commit próprio. Usar a cópia local na prova para que uma atualização externa não mude o experimento.

## 2. Estabelecer a linha de base

Servir uma página HTML e CSS por HTTP local, com módulos JavaScript e WebGL2. Usar um servidor estático já disponível, por exemplo o de Python se instalado. Registrar no README apenas o comando efetivamente verificado. A prova independe do gerador do portfólio.

Começar em página própria com `overlay`. Esse modo cria um canvas sobre a janela e escuta eventos globais. Incluir botões e um link de teste para detectar interferência. Comparar a interação nativa ligada e desligada, inclusive os rastros dos próprios peixes. Se houver conflito, avaliar filtrar eventos na origem ou isolar a cena em um iframe de mesma origem. Comparar foco, toque, rolagem, redimensionamento e volume de alterações antes de escolher. A captura de HTML fica fora da prova.

| Responsabilidade | Limite proposto |
| --- | --- |
| Controlador | Receber comandos, indicar estado, distinguir pausa manual de aba oculta e preservar a navegação em caso de falha. |
| Adaptador | Carregar uma única versão do motor por vez, traduzir coordenadas e opções e comunicar falhas ou recursos indisponíveis. |
| Motor | Manter o estado dos animais, da comida e da superfície, atualizar o tempo e desenhar a cena. |

## 3. Isolar as adaptações

Primeiro medir o original e testar a interface pública. Usar `start` para iniciar, `set` para parâmetros da água, `splash` para perturbação e `stop` para encerrar. A quantidade de peixes é uma opção inicial. A composição por espécie e a paleta completa exigem investigação interna.

Usar a visualização formatada do navegador para ler a distribuição minificada. Se for preciso mudar o motor, criar uma cópia de trabalho em `vendor/underwater/adaptado/`. Separar qualquer formatação mecânica das alterações funcionais. Manter uma mudança por vez, com finalidade, trecho afetado, comparação e resultado no registro de origem. Na troca de revisão, reavaliar cada alteração contra o novo original.

Priorizar dois experimentos curtos. Para a pausa, suspender atualizações e desenho contínuo, preservar o último quadro e corrigir relógios e ações pendentes ao retomar. Para alimentar, expor o caminho interno do gesto prolongado, incluindo o estado de alimentação recente, para um botão HTML. Registrar separadamente se cada operação funciona, exige extensão ou permanece bloqueada.

## 4. Protocolo de testes proposto

Usar as ferramentas do navegador para inspecionar console, rede, elementos, eventos, desempenho e memória. Começar em um navegador disponível e repetir o fluxo principal em outro motor de navegador quando possível. Registrar ambientes indisponíveis.

| Teste | Procedimento e evidência esperada |
| --- | --- |
| Inicialização e isolamento | Abrir a página, iniciar duas vezes e redimensionar. Conferir uma única cena, proporções corretas e ausência de efeitos indesejados ao usar controles, foco e rolagem. |
| Encerramento | Repetir dez ciclos de início e parada. Aguardar o fim das transições. Comparar canvas, eventos, atividade contínua e memória após os ciclos 1, 5 e 10. Conferir a rotina de liberação WebGL. Memória JavaScript sozinha não comprova liberação da GPU. |
| Pausa e visibilidade | Pausar com uma onda e alimento ativos por dez segundos. Conferir quadro estável e ausência de atualização contínua. Ocultar e reabrir a aba, confirmar a pausa manual e retomar sem salto nem rajada de ações atrasadas. |
| Comida e água | Comparar gesto prolongado com botão por teclado. Verificar uma porção por acionamento, busca pelas carpas e remoção dos grãos. Testar uma perturbação em posição conhecida antes e depois de redimensionar. |
| População e temas | Contar os perfis gerados ao solicitar cinco peixes. Mapear onde controlar a distribuição, o fundo e a luz. Distinguir ajustes públicos de alterações internas para Marfim e Jade. |
| Falhas | Simular ausência de WebGL2 e, se disponível, perda de contexto pela extensão de teste do navegador. Conferir mensagem, navegação, alternativa estática e ausência de ciclo residual. |
| Custo inicial | Após aquecimento, medir 30 segundos por configuração, com a mesma população, resolução e sequência de ações. Comparar original e adaptação. Registrar FPS, intervalo médio entre quadros e percentil 95 em milissegundos. |

Guardar em `docs/evidencias/` apenas registros produzidos. Identificar revisão do Aquário e do motor, navegador, sistema, aparelho ou GPU, área visível, densidade de pixels, opções, procedimento, resultado e limitação. O percentil 95 mostra o intervalo abaixo do qual ficam 95% das amostras. As metas finais de 60 FPS no desktop e 30 FPS no celular real serão avaliadas na V1.

## 5. Decisão de passagem

Avançar para o estudo dos peixes quando o original for reproduzível, a cena iniciar e encerrar repetidamente sem interferência persistente, houver uma medição inicial e estiver documentado o caminho para pausa, alimentação, população e temas. Cada pendência deve indicar impacto e próximo teste. Se a integração impedir a navegação ou acumular instâncias, resolver o isolamento antes de avançar. A prova pode concluir que a abordagem precisa mudar.
