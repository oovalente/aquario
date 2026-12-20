# P3.1 — Enquadramentos do Aquário

Abra a [prova local](index.html) no navegador dentro do repositório. Cada figura abre o PNG original. São 19 arquivos em 20 posições, com a Kohaku reta reaproveitada em duas leituras. Os quatro PNGs nesta pasta documentam a composição para revisão. Para publicação, usar as fontes vinculadas no HTML.

| Capítulo | Material | Escolha de enquadramento |
| --- | --- | --- |
| 1 · Contexto | C01 · `assets/projects/aquario.svg` do portfólio | Manter o quadrado ilustrativo inteiro, com viewBox de 600 × 600. A abertura sugere o tema e deixa a demonstração técnica para a narrativa. |
| 2 · Motor | I02 · Kohaku da 2.2.7 | Dois quadros de 180 × 230, lado a lado, em escala igual. Seguir o eixo da cabeça até a cauda para entender a curva do corpo no motor de Shu Ding. |
| 3 · HTML-in-Canvas | [Branco](letras.png), [Jade](jade.png) e [janela móvel](movel.png) | Empilhar água calma e onda em cada tema. Manter 610 × 135 por captura da 4.3.3-D, variante atual. Começar à esquerda em “Criei o Aquário”. A rolagem horizontal é compartilhada dentro de cada par. O branco é a demonstração principal e o Jade mostra o efeito sobre letras claras. |
| 4 · Direção artística | I05 · conceitos com IA | Mostrar os dois estudos inteiros em 3:2, em sequência, preservando as margens do lago. Identificar o marfim como estudo anterior ao branco liso. |
| 4 · Da referência ao motor | I06 · Butterfly | Manter a prancha de IA inteira em 3:2 e abaixo as duas curvas reais de 180 × 230. Observar a transparência dos véus nos dois fundos. |
| 4 · Variações | [I07 · cinco modelos](carpas.png) | Mesma pose reta sobre branco. Uma linha no desktop e duas colunas em telas estreitas. Conservar as diferenças naturais de tamanho e o espaço das sombras. |
| 5 · Resultado | I09 e I10 · validação 4.6 | Desktop inteiro em 2:1, um tema por linha. Retratos emulados de 390 × 844 lado a lado ou empilhados no celular. Manter o botão de tema e os controles no quadro para mostrar a adaptação da interface. |
| 6 · Créditos | [Fontes](../../../REFERENCES.md) | Encerrar com créditos textuais a Shu Ding pelo underwater.js e pela referência de integração. Explicitar a direção e as adaptações próprias e o apoio de IA no estudo, implementação e refinamento. |

As capturas de refração são instantes distintos com HTML-in-Canvas ativo. A posição dos peixes varia. A comparação com Overlay fica para outra etapa. As telas de validação registram a interface na data da captura e podem trazer o rótulo anterior “Jade”.

## Conferência local

Em 20/12/2026, a coluna do case no Chrome mediu 780 px em uma janela de 1440 px e 308 px em uma de 390 px. Na prova via Playwright, as 20 imagens abriram nas duas larguras, sem ampliação nem transbordamento da página. Verificado o alinhamento do par branco após deslocamento horizontal de 302 px. A simulação de largura não substitui um teste em aparelho físico.
