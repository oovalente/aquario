import { createScene } from './scene.mjs'

const byId = id => document.getElementById(id)
const touch = matchMedia('(any-pointer: coarse)')
let state
const scene = createScene(byId('lago'), render, bindInput)

function render(next) {
  state = next
  const { active, ready, manual, status, message } = next
  const jade = byId('lago').dataset.lago === 'jade'
  byId('tema').textContent = (touch.matches ? '' : 'T · ') + (jade ? 'Claro' : 'Jade profundo')
  document.title = jade ? 'Aquário · Jade profundo' : 'Aquário'
  byId('estado').textContent = status
  byId('aviso').textContent = message || (active && !ready ? status : '')
  const action = active ? 'encerrar' : 'iniciar'
  const pause = manual ? 'retomar' : 'pausar'
  byId('alternar').textContent = touch.matches ? (active ? 'Encerrar' : 'Toque para iniciar') : 'W · ' + action
  byId('pausa').textContent = ready ? (touch.matches ? pause : 'Espaço · ' + pause) : ''
  byId('alimentar').textContent = next.running ? (touch.matches ? 'Toque · alimentar' : 'Clique · alimentar') : ''
}

function toggle() {
  if (state.active) scene.end()
  else scene.start()
}

function keydown(event) {
  if (event.ctrlKey || event.metaKey || event.altKey || event.isComposing) return
  const key = event.key.toLowerCase()
  if (event.target === byId('tema') && [' ', 'enter'].includes(key)) return
  if (key !== 't' && key !== 'w' && (!state.ready || ![' ', 'enter', 'a'].includes(key))) return
  event.preventDefault()
  event.stopImmediatePropagation()
  if (event.repeat) return
  if (key === 't') scene.toggleTheme()
  if (key === 'w') toggle()
  if (key === ' ') scene.togglePause()
  if (key === 'enter') scene.feed()
  if (key === 'a') scene.splash()
}

function bindInput(win) {
  // O foco passa ao documento da cena depois do primeiro clique.
  win.addEventListener('keydown', keydown, true)
  let down
  win.addEventListener('pointerdown', event => {
    // Substitui a alimentação contínua do motor por uma porção por clique.
    event.stopImmediatePropagation()
    down = state.running && event.isPrimary && event.button === 0 ? event : null
  }, true)
  win.addEventListener('pointermove', event => {
    if (down && Math.hypot(event.clientX - down.clientX, event.clientY - down.clientY) > 10) down = null
  }, true)
  win.addEventListener('pointercancel', () => { down = null }, true)
  win.addEventListener('click', event => {
    if (down && event.button === 0) scene.feed(event.clientX, event.clientY)
    down = null
  }, true)
}

window.addEventListener('keydown', keydown)
touch.addEventListener('change', () => render(state))
byId('lago').addEventListener('click', () => { if (!state.active && touch.matches) scene.start() })
byId('tema').onclick = event => {
  scene.toggleTheme()
  if (event.detail) event.currentTarget.blur()
}
byId('alternar').onclick = toggle
byId('pausa').onclick = scene.togglePause
