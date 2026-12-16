import { mount } from './engine-adapter.mjs'
import { createPopulation } from './fish/population.mjs'

const byId = id => document.getElementById(id)
const start = byId('iniciar'), pause = byId('pausar'), stop = byId('parar')
const feed = byId('comida'), splash = byId('onda'), gestures = byId('interacao')
let scene, ready = false, manual = false, suspended = false

function render(message) {
  const hidden = document.hidden
  if (ready && suspended !== (manual || hidden)) {
    suspended = manual || hidden
    if (suspended) scene.pause()
    else scene.resume()
  }
  start.disabled = gestures.disabled = Boolean(scene)
  stop.disabled = !scene
  pause.disabled = !ready
  pause.textContent = manual ? 'Continuar' : 'Pausar'
  feed.disabled = splash.disabled = !ready || suspended
  byId('estado').textContent = message ?? (!scene ? 'Cena estática' :
    !ready ? 'Carregando…' : manual ? 'Pausado' : hidden ? 'Suspenso' : 'Em execução')
}

function end(message) {
  try {
    scene?.stop()
  } catch (error) {
    console.error(error)
    message = 'Falha ao encerrar a cena. Tente iniciar novamente.'
  } finally {
    scene = null
    ready = manual = suspended = false
    render(message)
  }
}

start.onclick = () => {
  if (scene) return
  scene = mount(byId('lago'), gestures.checked, createPopulation(), () => {
    ready = true
    render()
  }, () => end('Cena indisponível. Tente iniciar novamente.'))
  render()
}
pause.onclick = () => { manual = !manual; render() }
feed.onclick = () => scene.feed()
splash.onclick = () => scene.splash()
stop.onclick = () => end()
document.addEventListener('visibilitychange', () => { if (scene) render() })
window.addEventListener('pagehide', () => end())
render()
