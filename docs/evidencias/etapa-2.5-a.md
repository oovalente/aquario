# Etapa 2.5-A — Validação técnica

17/12/2026 · aplicação em e464cd3 · 8 carpas, 6 Blue Tangs, 35 prateados. Os ensaios preservaram o motor, a população e os controles. A avaliação artística e os vídeos ficam para 2.5-B.

## Estabilidade

No laboratório, o teste verificar.py abriu e encerrou a cena 50 vezes. Repetimos a rotina em uma execução separada com 100 ciclos, mantendo o intervalo de 350 ms e acrescentando coletas nos ciclos 75 e 100. Após cada coleta forçada de lixo, o Chrome registrou um documento e 33 ouvintes de eventos.

| Ciclo | Memória JavaScript em bytes, série de 50 | Série de 100 |
|---|---:|---:|
| 1 | 2.438.532 | 2.438.444 |
| 5 | 2.467.224 | 2.467.264 |
| 10 | 2.472.756 | 2.472.768 |
| 25 | 2.509.064 | 2.507.808 |
| 50 | 2.527.636 | 2.527.736 |
| 75 | — | 2.566.056 |
| 100 | — | 2.567.880 |

A segunda série cresceu 129.436 bytes no total, dos quais 1.824 nos últimos 25 ciclos. O crescimento desacelerou. Não vimos acúmulo de documentos ou ouvintes. Estas amostras não excluem vazamentos pequenos nem medem a memória gráfica.

## Alimentação

O teste destino_alimento.py acompanha os objetos até a remoção ou 45 s, com as sementes 19, 83 e 145 em 1000 × 700. Registra a ingestão pela chamada ao motor, a expiração pela vida do grão e a saída pela posição além da margem de 20 px. As contagens de ingestão são cumulativas.

| Cenário | Execuções | Grãos acompanhados | Até 15 s | Até 30 s | Expiraram | Saíram | Restantes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Referência, três pontos a 30, 60 e 120 Hz | 27 | 135 | 119 | 132 | 3 | 0 | 0 |
| A 5 px das quatro bordas, 60 Hz | 12 | 60 | 43 | 43 | 0 | 17 | 0 |
| Duas porções distantes, 60 Hz | 3 | 30 | 30 | 30 | 0 | 0 | 0 |
| 14 porções imediatas, 60 Hz | 3 | 180 | 152 | 175 | 5 | 0 | 0 |

Em cada rajada de 70 grãos, o limite de 60 descartou os dez mais antigos antes da primeira atualização. A última remoção ocorreu até 30,67 s. Nenhuma reserva persistiu após o fim dos grãos. Na referência, 13 dos 16 grãos ainda sem ingestão aos 15 s foram consumidos depois. Nas bordas, 17 de 60 saíram da simulação. Isso reduz a porção disponível perto do limite e merece acompanhamento.

## Regressões

- População e anatomia confirmaram 49 IDs, 784 valores de desenho, oito carpas e suas proporções. Os seis Blue Tangs reagiram e se recuperaram nos 18 ensaios.
- Susto e alimentação mantiveram a prioridade da fuga nas 24 combinações individuais. Nos três casos coletivos com impacto houve 4, 5 e 2 ingestões em 15 s, de cinco possíveis em cada caso.
- Em nado livre a distância média ao vizinho foi 18,1 px e o alinhamento 0,877. Os 35 peixes reagiram nos seis ensaios. A recomposição levou de 2,63 a 4,17 s após impacto e de 3,07 a 9,98 s após cursor rápido. Até 0,63% das observações individuais ficaram sem vizinho a menos de 90 px no cenário de cursor. A medida não resolve a questão de sobreposição visual.
- Passaram os testes de mouse, toque emulado, teclado, rastros, pausa, retomada, redimensionamento, reinício, navegação, perda de contexto e ausência de WebGL2. O teste de abas preservou a pausa manual e retomou apenas a cena que estava ativa. A reprodução pelo gerador coincidiu com a adaptação versionada.

## Desempenho

Windows 11 10.0.26300, Intel Core i7-1360P, Intel Iris Xe via ANGLE Direct3D 11, Chrome 159.0.8154.59 sem interface visível. Cena em modo overlay, qualidade padrão, DPR 1, semente 19, sem interação. Uma janela por vez, aquecimento de 3 s e 30 s de amostragem por configuração. As populações de 13 e 15 vêm de cc7884a e 9c23fa1. A de 18 acrescenta as três novas carpas à de 15. Todas usam o mesmo motor atual.

Os intervalos entre chamadas de requestAnimationFrame medem a cadência do navegador. Não são tempos de GPU nem comprovam que cada quadro chegou à tela. O percentil 95 indica o intervalo abaixo do qual ficaram pelo menos 95% das amostras. Os limiares de 25 e 50 ms são diagnósticos.

| Janela | Peixes | Intervalos | FPS | Média ms | P95 ms | Máximo ms | >25 ms | >50 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1000 × 700 | 13 | 1800 | 60,0 | 16,67 | 16,9 | 17,2 | 0 | 0 |
| 1000 × 700 | 15 | 1800 | 60,0 | 16,67 | 16,9 | 17,2 | 0 | 0 |
| 1000 × 700 | 18 | 1799 | 59,96 | 16,68 | 16,9 | 34,0 | 1 | 0 |
| 1000 × 700 | 49 | 1800 | 60,0 | 16,67 | 16,8 | 17,2 | 0 | 0 |
| 390 × 844 | 13 | 1800 | 60,0 | 16,67 | 16,8 | 17,1 | 0 | 0 |
| 390 × 844 | 15 | 1800 | 60,0 | 16,67 | 16,9 | 17,3 | 0 | 0 |
| 390 × 844 | 18 | 1800 | 60,0 | 16,67 | 16,9 | 17,5 | 0 | 0 |
| 390 × 844 | 49 | 1800 | 60,0 | 16,67 | 16,9 | 17,3 | 0 | 0 |

A cena com 49 peixes atingiu a meta desktop de 60 FPS nas duas janelas medidas. Uma rodada por configuração não estabelece desempenho sustentado em outros aparelhos. A meta de 30 FPS em celular real segue sem verificação. Os JSON brutos ficaram em resultados-locais/20261217-083539-464820, diretório local ignorado pelo Git.

## Parecer

Sem bloqueador técnico reproduzido no computador testado. A perda de grãos junto às bordas e a memória gráfica sem medição são limitações registradas. A revisão de densidade em movimento e os vídeos pertencem à 2.5-B, ainda não iniciada. Não houve mudança no comportamento do lago.
