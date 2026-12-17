// Uma reserva por carpa e por grão. A identidade do objeto sobrevive a splice e shift.
function assignKoiFood(fish, pellets, previous, pointer, impacts) {
  if (!pellets?.length || !fish.some(f => f.species === 0 && f.id)) return null
  const candidates = []
  for (const koi of fish) {
    if (koi.species !== 0 || !koi.id || koi.flee >= 0.4) continue
    // O motor resolve a mordida antes da virada. Liberar o grão já no quadro do susto.
    if (koi.escape || ((impacts.length || pointer.inside) &&
        senseKoiThreat(koi, gJ[koi.species].fleeRadius, pointer, impacts).start)) continue
    const offset = koi.L * 0.38 * (1 + (0.5 - koi.z) * 0.14) * Math.cos(koi.pitch)
    const x = koi.x + Math.cos(koi.a) * offset
    const y = koi.y + Math.sin(koi.a) * offset
    for (const grain of pellets) {
      if (grain.delay > 0 || grain.z < 0) continue
      const distance = Math.hypot(grain.x - x, grain.y - y)
      if (distance >= 560) continue
      // Evitar trocas por pequenas oscilações, permitindo que outra carpa mais perto assuma.
      const bonus = previous?.get(koi) === grain ? koi.L * 0.65 : 0
      const score = distance + Math.abs(grain.z - koi.z) * 250 - bonus
      candidates.push({koi, grain, score})
    }
  }
  candidates.sort((a,b) => a.score - b.score)
  const targets = new Map(), taken = new Set()
  for (const {koi, grain} of candidates) {
    if (targets.has(koi) || taken.has(grain)) continue
    targets.set(koi, grain)
    taken.add(grain)
  }
  return targets
}

// Ajustar o avanço apenas durante a busca. Dar tempo para alinhar a boca em profundidade.
function approachKoiFood(koi, distance, dt) {
  const ratio = Math.min(1, distance / koi.L)
  const speed = koi.cruise * (0.12 + 1.15 * ratio)
  koi.v += (speed - koi.v) * (1 - Math.exp(-dt * (ratio < 0.5 ? 10 : 3)))
}
