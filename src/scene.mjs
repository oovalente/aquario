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

  function start(interactive = true) {
    if (scene) return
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
    toggleTheme() {
      const jade = container.dataset.lago !== 'jade'
      if (ready) scene.setJade(jade)
      container.dataset.lago = jade ? 'jade' : 'claro'
      for (const image of container.querySelectorAll('source, img')) {
        const attr = image.tagName === 'IMG' ? 'src' : 'srcset'
        image.setAttribute(attr, image.getAttribute(attr).replace(/assets\/(jade|lago)-/, jade ? 'assets/jade-' : 'assets/lago-'))
      }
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
