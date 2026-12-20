import { createScene } from './scene.mjs'

const byId = id => document.getElementById(id)
const theme = byId('tema')
const command = byId('comando')
let state
let down
const scene = createScene(byId('lago'), render, bindInput)

function render(next) {
  down = null
  state = next
  const { active, ready, status, message } = next
  const jade = byId('lago').dataset.lago === 'jade'
  const label = jade ? 'Ativar modo Claro (Branco liso)' : 'Ativar modo Escuro (Jade profundo)'
  theme.setAttribute('aria-label', label)
  byId('destino').textContent = jade ? 'Claro' : 'Escuro'
  theme.title = label + ' (T)'
  document.title = jade ? 'Aquário · Jade profundo' : 'Aquário'
  const output = byId('estado')
  if (output.textContent !== status) output.textContent = status
  const hint = byId('acoes').querySelector('p')
  const instruction = !active ? 'Escolha Iniciar para ver o lago em movimento.' :
    next.manual ? 'Cena pausada. Escolha Continuar para retomar.' :
    next.running ? 'Toque na água para alimentar os peixes.' : status
  if (hint.textContent !== instruction) hint.textContent = instruction
  for (const option of command.options) {
    switch (option.value) {
      case 'iniciar': option.disabled = active; break
      case 'encerrar': option.disabled = !active; break
      case 'pausa':
        option.textContent = next.manual ? 'Continuar' : 'Pausar'
        option.disabled = !ready
        break
      case 'reiniciar': option.disabled = !ready; break
      case 'alimentar':
      case 'agitar': option.disabled = !next.running; break
    }
  }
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
  if (event.target === command || event.target?.isContentEditable) return
  if (event.target === theme && [' ', 'enter'].includes(key)) return
  if (key === 'enter' && event.target.closest?.('a')) return
  if (key !== 't' && key !== 'w' && (!state.ready || ![' ', 'enter', 'a', 'r'].includes(key))) return
  event.preventDefault()
  event.stopImmediatePropagation()
  if (event.repeat) return
  if (key === 't') scene.toggleTheme()
  if (key === 'w') toggle()
  if (key === 'r') scene.restart()
  if (key === ' ') scene.togglePause()
  if (key === 'enter') scene.feed()
  if (key === 'a') scene.splash()
}

function bindInput(win, signal) {
  // O HTML recebe os gestos reais. O motor acompanha o ponteiro em coordenadas da janela.
  const options = { signal, passive: true }
  const freeArea = target => !target.closest('header, section, .marca, button, a, #aviso, #estado')
  const cancel = () => { down = null }
  function checkPointer(event) {
    if (!down) return
    if (event.pointerId !== down.pointerId ||
        Math.hypot(event.clientX - down.clientX, event.clientY - down.clientY) > 10) cancel()
  }
  window.addEventListener('pointerdown', event => {
    down = freeArea(event.target) && state.running && event.isPrimary && event.button === 0 &&
      !event.ctrlKey && !event.metaKey && !event.altKey && !event.shiftKey ? event : null
  }, options)
  window.addEventListener('pointermove', event => {
    checkPointer(event)
    if (win !== window && state.running) win.dispatchEvent(new win.PointerEvent('pointermove', event))
  }, options)
  document.documentElement.addEventListener('pointerleave', event => {
    // No toque, pointerleave pode anteceder o clique da mesma interação.
    if (event.pointerType === 'mouse') down = null
    if (win !== window) win.document.documentElement.dispatchEvent(new win.PointerEvent('pointerleave'))
  }, options)
  window.addEventListener('pointerup', event => {
    checkPointer(event)
    if (!freeArea(event.target)) cancel()
  }, options)
  window.addEventListener('pointercancel', cancel, options)
  window.addEventListener('blur', cancel, options)
  window.addEventListener('scroll', cancel, { ...options, capture: true })
  window.addEventListener('click', event => {
    if (down && event.detail > 0 && event.button === 0 && freeArea(event.target) &&
        window.getSelection()?.isCollapsed) {
      scene.feed(event.clientX, event.clientY)
    }
    down = null
  }, options)
}

window.addEventListener('keydown', keydown)
command.onchange = () => {
  const action = command.value
  command.value = ''
  down = null
  if (action === 'iniciar') scene.start()
  if (action === 'pausa') scene.togglePause()
  if (action === 'alimentar') scene.feed()
  if (action === 'agitar') scene.splash()
  if (action === 'reiniciar') scene.restart()
  if (action === 'encerrar') scene.end()
}
byId('acoes').hidden = false
theme.hidden = false
theme.onclick = event => {
  scene.toggleTheme()
  if (event.detail) event.currentTarget.blur()
}
