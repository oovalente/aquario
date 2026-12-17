// Medidas de referência do motor, em pixels CSS. As posições são frações do lago.
const koi = [
  { id: 'koi-01', anatomy: 1, pigment: 'kohaku', variety: 'Kohaku', seed: 0.040, length: 120, x: .25, y: .24, angle: .45 },
  { id: 'koi-02', anatomy: 2, pigment: 'tancho', variety: 'Tancho', seed: 0.108, length: 126, x: .73, y: .17, angle: 2.8 },
  { id: 'koi-03', anatomy: 3, pigment: 'sanke', variety: 'Sanke', seed: 0.120, length: 114, x: .82, y: .57, angle: 2.2 },
  { id: 'koi-04', anatomy: 4, pigment: 'ogon', variety: 'Ogon dourada', seed: 0.542, length: 126, x: .56, y: .82, angle: 3.3 },
  { id: 'koi-05', anatomy: 5, veil: true, pigment: 'platinum', variety: 'Butterfly platinada', seed: 0.132, length: 114, x: .23, y: .63, angle: -.35, fancy: true },
]

// Reutilizar inclusive a semente de pigmentação de cada modelo.
const additionalKoi = [
  { ...koi[0], id: 'koi-06', length: 108, x: .42, y: .09, angle: 2.95 },
  { ...koi[2], id: 'koi-07', length: 120, x: .255, y: .86, angle: -.41 },
  { ...koi[0], id: 'koi-08', length: 132, x: .84, y: .835, angle: 3.77 },
]

// Perfil 2 do motor de Shu Ding. Cada Blue Tang escolhe o próprio destino.
const tangs = [
  { id: 'tang-01', seed: .31, length: 52, x: .16, y: .43, angle: -.42 },
  { id: 'tang-02', seed: .76, length: 58, x: .71, y: .68, angle: 3.55 },
  { id: 'tang-03', seed: .24, length: 48, x: .49, y: .25, angle: .38 },
  { id: 'tang-04', seed: .53, length: 55, x: .82, y: .413, angle: 2.55 },
  { id: 'tang-05', seed: .62, length: 50, x: .39, y: .72, angle: 3.6 },
  { id: 'tang-06', seed: .87, length: 60, x: .11, y: .12, angle: .8 },
]

// O shader existente usa a semente para escolher a pigmentação.
// O agrupamento inicial compartilha o mesmo rumo e o destino coletivo do motor.
export function createPopulation() {
  const school = Array.from({ length: 35 }, (_, index) => {
    const row = Math.floor(index / 7)
    const col = index % 7
    return {
      id: 'cardume-' + String(index + 1).padStart(2, '0'),
      species: 1,
      seed: index < 8 ? (index + 1) / 10 : (index * 37 % 101) / 101,
      length: 26 + index % 8,
      x: .29 + col * .065 + row * .013 + .016 * Math.sin(index * 4),
      y: .375 + row * .044 - col * .012 + .008 * Math.cos(index * 2.2),
      angle: 2.85 + .09 * Math.sin(index),
      fancy: false,
    }
  })
  return [
    ...[...koi, ...additionalKoi].map(fish => ({ species: 0, fancy: false, ...fish })),
    ...school,
    ...tangs.map(fish => ({ species: 2, fancy: false, ...fish })),
  ]
}
