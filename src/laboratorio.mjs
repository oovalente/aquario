import { createScene } from './scene.mjs'

const byId = id => document.getElementById(id)
const start = byId('iniciar'), pause = byId('pausar'), stop = byId('parar')
const feed = byId('comida'), splash = byId('onda'), gestures = byId('interacao')

const scene = createScene(byId('lago'), ({ active, ready, manual, running, status }) => {
  start.disabled = gestures.disabled = active
  stop.disabled = !active
  pause.disabled = !ready
  pause.textContent = manual ? 'Continuar' : 'Pausar'
  feed.disabled = splash.disabled = !running
  byId('estado').textContent = status
})
start.onclick = () => scene.start(gestures.checked)
pause.onclick = scene.togglePause
feed.onclick = () => scene.feed()
splash.onclick = scene.splash
stop.onclick = () => scene.end()
