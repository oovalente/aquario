# Etapa 4 — Interações e controles

## 4.1 — Diagnóstico de 19/12/2026

Revisão `3cd72be`, Chrome 159.0.8154.110 no Windows, com mouse, teclado e toque emulado. Nenhuma alteração na aplicação ou no motor. Os requisitos RF e RA citados estão em [requisitos](requisitos.md).

### Controles disponíveis

| Entrada | Resultado atual |
| --- | --- |
| W | Inicia a cena estática ou encerra a ativa, inclusive durante a pausa. |
| Espaço | Pausa ou retoma a cena pronta. |
| Enter | Solta cinco grãos no centro durante o nado. |
| A | Agita a água no centro durante o nado. |
| T ou controle do tema | Alterna entre Branco liso e Jade profundo, inclusive em repouso e pausa. |
| Clique ou toque no lago ativo | Solta uma porção no ponto escolhido. Em tela de toque, o primeiro toque em repouso inicia sem alimentar. |
| Movimento e arraste | Produzem rastros. A distância ao ponto inicial determina se o clique ainda pode alimentar. |
| Rodapé em tela de toque | Inicia, encerra, pausa, retoma e troca o tema. |

Quando o foco está no controle de tema, Enter e Espaço ativam esse controle. O tratamento em [main.mjs](../src/main.mjs) preserva essa convenção do teclado. Os atalhos também são escutados dentro do documento do lago. A cena começa estática e a pausa manual é distinta da suspensão por aba oculta.

### Evidências e pendências

1. **Clique sob as instruções (RF-05).** Em 1000 × 700, iniciar com W e clicar no texto “Espaço · pausar”. A cena seguiu em execução e o motor recebeu cinco grãos em (373, 662). O CSS deixa o clique atravessar os textos de iniciar, encerrar, pausar e alimentar no desktop. Apenas o tema recebe o clique diretamente. Verificar que uma ação no rodapé jamais alimente por engano.
2. **Bordas (RF-06).** Em 1000 × 700, a 5 px de cada margem, 12 ensaios com sementes 19, 83 e 145 deram 43 ingestões e 17 saídas em 60 grãos. Na referência, 132 de 135 foram ingeridos e três expiraram. Em uma repetição instrumentada, contamos os centros fora do retângulo logo após distribuir a comida, antes da primeira atualização. Foram 21 de 60 nas bordas e zero de 135 na referência. A contagem inicial e as saídas finais medem momentos diferentes. O motor espalha grãos num raio de até 28 px com velocidade inicial para fora do centro da porção. Só remove por posição além da margem de 20 px. Avaliar a distribuição antes de cogitar mudanças nas carpas. O limite de 60 partículas foi respeitado.
3. **Clique e arraste.** Partindo de (100, 100), mover o mouse 10 px e soltar gerou uma porção. Com 11 px não houve alimentação. Um evento sintético de cancelamento antes de soltar também impediu a porção. O clique mantido por 700 ms produziu uma única porção. O limite atual é estritamente maior que 10 px, conforme o código. Falta conferir movimentos involuntários e cancelamentos reais em celular.
4. **Reinício (RF-09).** Em Jade, pausar e usar W duas vezes preservou o tema e iniciou a nova cena em execução. Encerrar limpa a pausa por definição em [scene.mjs](../src/scene.mjs). Falta uma ação de reinício que preserve a pausa manual. R é uma proposta. H para ocultar instruções é opcional.
5. **Foco e alvos (RA-01 a RA-07).** Somente o tema entra na ordem de Tab entre os controles do rodapé. Início e pausa usam textos sem foco nativo. Em 390 × 700 com toque emulado, “pausar” mediu 41 × 44 e “Claro” 35 × 44 pixels CSS, abaixo dos 44 × 44 definidos no projeto. “Encerrar” mediu 55 × 44 e “Jade profundo” 90 × 44. Falta confrontar o botão de alimentação previsto em RF-06 com a interface imersiva e garantir acesso por teclado e toque às ações de alimentar e agitar. Verificar leitor de tela, contraste sobre ondas, zoom de 200% e navegação em aparelho físico.

### Reprodução e limites

Com o [servidor local](../README.md) na porta 8765, executar `python tools/imersao.py` e `python tools/destino_alimento.py`. Passaram as duas entradas com mouse e toque emulado, incluindo redimensionamento, pausa e troca de tema. O segundo script acompanha os grãos até consumo, expiração ou saída. Os testes adicionais de foco, tamanho, cancelamento, clique sob o rodapé e contagem inicial foram sondagens temporárias no navegador. Para repetir, medir os elementos com `getBoundingClientRect()`, consultar `document.elementFromPoint` e observar as chamadas a `D.feed` como em imersao.py. Para a contagem inicial, inspecionar `pond.pellets` logo após `pond.feed` no ensaio de destino.

### Sequência proposta, ainda sem implementação

- **4.2** — Alimentação e gestos. Priorizar distribuição nas bordas e impedir porções acidentais ao usar o rodapé. Conferir cantos e preservar a porção de cinco grãos.
- **4.3** — Atalhos e experiência imersiva. Definir reinício e instruções discretas. Manter W para encerrar.
- **4.4** — Toque e acessibilidade. Resolver foco, dimensões e equivalência de ações sem painel permanente.
- **4.5** — Repetir os cenários nos dois temas e registrar limitações antes da validação da V1.
