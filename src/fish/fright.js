// Incorporado a dJ.update por tools/adaptar.py. Distâncias em px, tempos em segundos.
function senseKoiThreat(fish, radius, pointer, impacts) {
  let intensity = 0, awayX = 0, awayY = 0
  function consider(source, range, weight) {
    const x = fish.x - source.x, y = fish.y - source.y
    const distance = Math.hypot(x, y)
    const strength = weight * (1 - distance / range)
    if (strength <= intensity) return
    intensity = strength
    awayX = distance ? x / distance : Math.cos(fish.a)
    awayY = distance ? y / distance : Math.sin(fish.a)
  }

  for (const impact of impacts) consider(impact, radius * 1.5, Math.min(2, impact.strength))
  if (pointer.inside && pointer.fed >= 5 && pointer.idle < 1) {
    const speed = Math.min(1, (pointer.koiSpeed ?? pointer.speed) / 1000)
    consider(pointer, radius * (0.72 + 0.7 * speed),
      (0.08 + 1.5 * speed * speed) * (1 - pointer.idle))
  }

  return {intensity, awayX, awayY, start: intensity >= 0.32 && fish.startle === 0}
}

function steerKoi(fish, radius, pointer, impacts, width, height, margin, dt, dx, dy) {
  let {intensity, awayX, awayY, start} = senseKoiThreat(fish, radius, pointer, impacts)
  // Uma passagem lenta só desvia o rumo. O intervalo entre arrancadas é do motor.
  if (start) {
    const force = Math.min(1, intensity)
    const pad = Math.max(margin, fish.L * 0.8)
    const wall = distance => 1.6 * Math.max(0, 1 - distance / pad)
    awayX += wall(fish.x) - wall(width - fish.x)
    awayY += wall(fish.y) - wall(height - fish.y)
    const angle = Math.atan2(awayY, awayX)
    const delta = YQ(fish.a, angle)
    fish.startleDir = Math.sign(delta) || 1
    fish.escapeTurn = Math.min(Math.abs(delta) * 0.75, 0.55 + force)
    fish.startle = 1
    fish.flee = 0.25 + force * 0.85
    fish.mode = 'burst'
    fish.modeT = 0.35 + force * 0.45
    fish.escape = {
      x: Math.cos(angle), y: Math.sin(angle), force, age: 0,
      depth: Math.min(0.92, fish.z + force * 0.32)
    }
  }
  const escape = fish.escape
  if (escape) {
    const weight = (1 - escape.age / 0.75) * (3 + 4 * escape.force)
    dx += escape.x * weight
    dy += escape.y * weight
    escape.age += dt
    if (escape.age >= 0.75) fish.escape = null
  } else if (intensity > 0 && intensity < 0.32) {
    dx += awayX * intensity * 2
    dy += awayY * intensity * 2
  }
  return [dx, dy]
}
