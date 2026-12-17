# Etapa 3 — Água, iluminação e temas

Planejamento de 17/12/2026. A [direção artística](direcao-artistica.md) e o [relatório da Etapa 2](evidencias/etapa-2.5-a.md) orientam a comparação. Manter uma simulação para os 49 peixes e variar apenas a aparência. Preservar os arquivos originais de Shu Ding e registrar as adaptações no gerador e na procedência do motor.

## 3.1 — Referência e água

Usar a cena atual como referência do claro. Manter o fundo branco uniforme `#FFFFFF` e a água incolor. Não aplicar textura mineral, grão, gradiente, marfim ou jade no fundo. Registrar uma cena em repouso, uma passagem dos peixes, um arraste e um impacto com a tecla A. Repetir nos mesmos pontos e instantes em paisagem e retrato.

Reaproveitar a simulação de ondas. Conferir amplitude, refração (deslocamento aparente da imagem sob a água) e dissipação. Ajustar somente se a onda esconder o peixe, deformar demais sua silhueta ou deixar resíduos em repouso. Preservar a relação entre estímulo e reação. Alimentar por clique continua sem disparar susto.

## 3.2 — Luz e sombras

Usar a iluminação lateral e as sombras existentes. Observar a Tancho e os véus da Butterfly sobre o branco, as escamas da Ogon sob os reflexos e os prateados em curva. A sombra deve acompanhar o corpo e a profundidade. As linhas de luz concentradas pela superfície, chamadas cáusticas, devem acompanhar a onda sem criar manchas fixas. No claro, conferir áreas livres longe das sombras antes e depois da dissipação.

## 3.3 — Jade profundo

Aplicar apenas no escuro a referência de `#042922` nas margens e `#10574D` ao centro. Começar com luz difusa e reflexos discretos. Conferir se o cardume continua legível e se o azul e a cauda amarela dos Blue Tangs se distinguem da água. Manter pigmentos, tamanhos, posições e enquadramento para comparar os temas.

## 3.4 — Troca de tema

Separar a escolha de cores e luz do ciclo de vida da cena. Atualizar parâmetros de desenho no mesmo contexto WebGL2. Quando pausado, redesenhar a aparência sem avançar o relógio. Durante o nado, conservar trajetórias, ondas, grãos, reservas e recuperação do susto. Não recriar o lago. Fornecer alternativa estática para ambos os temas e respeitar movimento reduzido. Proposta para teste: tecla T e ação acessível por toque, sem painel permanente. O atalho ainda não está definido.

## 3.5 — Validação

- Comparar a mesma cena congelada nos dois temas. Conferir 49 IDs e igualdade de posições, velocidades, fases, comida, ondas e pausa antes e após a troca. Voltar ao branco sem resíduo verde.
- Testar troca em movimento, após alimentação, durante uma onda, em pausa e com a aba suspensa. Conferir reinício, redimensionamento e indisponibilidade de WebGL2.
- Repetir as regressões da Etapa 2 e medir cada tema por 30 s após aquecimento. Registrar dispositivo, navegador, resolução, DPR, média e percentil 95. Metas de 60 FPS no desktop e pelo menos 30 FPS em celular real. Registrar o que permanecer sem medição.
- Guardar comparações de repouso e movimento e indicar limitações. A integração definitiva dos controles segue na Etapa 4.
