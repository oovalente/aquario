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
  byId('destino').textContent = jade ? 'Claro' : 'Jade'
  theme.title = label + ' (T)'
  document.title = jade ? 'Aquário · Jade profundo' : 'Aquário'
  byId('estado').textContent = status
  byId('aviso').textContent = message || (active && !ready ? status : '')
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

function bindInput(win, signal) {
  // O HTML recebe os gestos reais. O motor acompanha o ponteiro em coordenadas da janela.
  const options = { signal, passive: true }
  const freeArea = target => !target.closest('header, section, .marca, button, a, #aviso')
  let down
  window.addEventListener('pointerdown', event => {
    down = freeArea(event.target) && state.running && event.isPrimary && event.button === 0 ? event : null
  }, options)
  window.addEventListener('pointermove', event => {
    if (down && Math.hypot(event.clientX - down.clientX, event.clientY - down.clientY) > 10) down = null
    if (win !== window && state.running) win.dispatchEvent(new win.PointerEvent('pointermove', event))
  }, options)
  document.documentElement.addEventListener('pointerleave', event => {
    // No toque, pointerleave pode anteceder o clique da mesma interação.
    if (event.pointerType === 'mouse') down = null
    if (win !== window) win.document.documentElement.dispatchEvent(new win.PointerEvent('pointerleave'))
  }, options)
  window.addEventListener('pointercancel', () => { down = null }, options)
  window.addEventListener('click', event => {
    if (down && event.button === 0 && freeArea(event.target)) {
      scene.feed(event.clientX, event.clientY)
    }
    down = null
  }, options)
}

window.addEventListener('keydown', keydown)
theme.hidden = false
theme.onclick = event => {
  scene.toggleTheme()
  if (event.detail) event.currentTarget.blur()
}
