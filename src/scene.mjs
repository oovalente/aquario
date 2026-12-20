import { mount } from './engine-adapter.mjs'
import { createPopulation } from './fish/population.mjs'

export function createScene(container, update, bindInput) {
  let scene, ready = false, manual = false, suspended = false

  function render(message) {
    const hidden = document.hidden
    if (ready && suspended !== (manual || hidden)) {
      suspended = manual || hidden
      if (suspended) scene.pause()
      else scene.resume()
    }
    const status = message ?? (!scene ? 'Cena estática' :
      !ready ? 'Carregando…' : manual ? 'Pausado' : hidden ? 'Suspenso' : 'Em execução')
    update({ active: Boolean(scene), ready, manual, running: ready && !suspended, status, message })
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

  function start(interactive = true, paused = false) {
    if (scene) return
    manual = paused
    scene = mount(container, interactive, createPopulation(), () => {
      ready = true
      render()
    }, () => end('Cena indisponível. Tente iniciar novamente.'), bindInput)
    render()
  }

  document.addEventListener('visibilitychange', () => { if (scene) render() })
  window.addEventListener('pagehide', () => end())
  render()
  return {
    start, end,
    restart() {
      if (!ready) return
      const paused = manual
      end()
      start(true, paused)
    },
    toggleTheme() {
      const jade = container.dataset.lago !== 'jade'
      container.dataset.lago = jade ? 'jade' : 'claro'
      scene?.setJade(jade)
      render()
    },
    togglePause() {
      if (!ready) return
      manual = !manual
      render()
    },
    feed(x, y) { if (ready && !suspended) scene.feed(x, y) },
    splash() { if (ready && !suspended) scene.splash() },
  }
}
