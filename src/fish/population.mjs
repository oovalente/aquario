// Medidas de referência do motor, em pixels CSS. As posições são frações do lago.
const koi = [
  { id: 'koi-01', anatomy: 1, pigment: 'kohaku', variety: 'Kohaku', seed: 0.040, length: 120, x: .25, y: .24, angle: .45 },
  { id: 'koi-02', anatomy: 2, pigment: 'tancho', variety: 'Tancho', seed: 0.108, length: 126, x: .73, y: .17, angle: 2.8 },
  { id: 'koi-03', anatomy: 3, pigment: 'sanke', variety: 'Sanke', seed: 0.120, length: 114, x: .82, y: .57, angle: 2.2 },
  { id: 'koi-04', anatomy: 4, pigment: 'ogon', variety: 'Ogon dourada', seed: 0.542, length: 126, x: .56, y: .82, angle: 3.3 },
  { id: 'koi-05', anatomy: 5, veil: true, pigment: 'platinum', variety: 'Butterfly platinada', seed: 0.132, length: 114, x: .23, y: .63, angle: -.35, fancy: true },
]

// Perfil 2 do motor de Shu Ding. Cada Blue Tang escolhe o próprio destino.
const tangs = [
  { id: 'tang-01', seed: .31, length: 52, x: .16, y: .43, angle: -.42 },
  { id: 'tang-02', seed: .76, length: 58, x: .71, y: .68, angle: 3.55 },
]

// O shader existente usa a semente para escolher a pigmentação.
// O agrupamento inicial compartilha o mesmo rumo e o destino coletivo do motor.
export function createPopulation() {
  const school = Array.from({ length: 8 }, (_, index) => ({
    id: 'cardume-0' + (index + 1),
    species: 1,
    seed: (index + 1) / 10,
    length: 26 + index,
    x: .49 + (index % 4) * .052,
    y: .40 + Math.floor(index / 4) * .09 - (index % 4) * .018,
    angle: 2.85,
    fancy: false,
  }))
  return [...koi.map(fish => ({ species: 0, fancy: false, ...fish })), ...school,
    ...tangs.map(fish => ({ species: 2, fancy: false, ...fish }))]
}
