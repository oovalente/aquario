import { createScene } from './scene.mjs'

const byId = id => document.getElementById(id)
const theme = byId('tema')
let state
const scene = createScene(byId('lago'), render, bindInput)

function render(next) {
  state = next
  const { active, ready, status, message } = next
  const jade = byId('lago').dataset.lago === 'jade'
  const label = jade ? 'Ativar Branco liso' : 'Ativar Jade profundo'
  theme.setAttribute('aria-label', label)
  theme.title = label + ' (T)'
  document.title = jade ? 'Aquário · Jade profundo' : 'Aquário'
  byId('estado').textContent = status
  byId('aviso').textContent = message || (active && !ready ? status : '')
  // A cena atual continua em tela inteira até a integração editorial.
  byId('editorial').inert = ready
  document.body.classList.toggle('em-cena', ready)
}

function toggle() {
  if (state.active) scene.end()
  else scene.start()
}

function keydown(event) {
  if (event.ctrlKey || event.metaKey || event.altKey || event.isComposing) return
  const key = event.key.toLowerCase()
  if (event.target === theme && [' ', 'enter'].includes(key)) return
  if (key === 'enter' && event.target.closest?.('a')) return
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
theme.hidden = false
theme.onclick = event => {
  scene.toggleTheme()
  if (event.detail) event.currentTarget.blur()
}
