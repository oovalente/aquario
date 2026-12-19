// O documento próprio limita os eventos globais à superfície do lago.
export function mount(container, interactive, population, ready, fail, bindInput) {
  const frame = document.createElement('iframe')
  frame.title = 'Lago interativo visto de cima'
  frame.src = 'cena.html'
  const editorial = container.hasAttribute('data-lago')
  const inputs = new AbortController()
  let engine
  const timer = setTimeout(fail, 12000)
  frame.onload = () => {
    clearTimeout(timer)
    if (!frame.isConnected) return
    try {
      const win = frame.contentWindow
      const ids = new Set()
      for (const fish of population) {
        if (!fish.id || ids.has(fish.id)) throw new Error('Identificador de peixe inválido ou duplicado')
        ids.add(fish.id)
      }
      bindInput?.(win, inputs.signal)
      const jade = container.dataset.lago === 'jade'
      if (editorial) {
        frame.tabIndex = -1
        win.document.body.style.background = 'transparent'
      }
      engine = win.motor.start({ mode: 'overlay', clearWater: 1, jade, editorial, fish: population.length, population, maxDpr: 1, interactive })
      const canvas = frame.contentDocument.querySelector('canvas')
      canvas.addEventListener('webglcontextlost', fail, { once:true })
      new win.MutationObserver(() => {
        if (frame.isConnected && !canvas.isConnected) fail()
      }).observe(frame.contentDocument.documentElement, { childList:true })
      ready()
    } catch (error) {
      console.error(error)
      fail()
    }
  }
  container.append(frame)
  return {
    setJade(jade) {
      engine.setJade(jade)
    },
    pause: () => engine.pause(),
    resume: () => engine.resume(),
    feed: (x = frame.clientWidth / 2, y = frame.clientHeight / 2) => engine.feed(x, y),
    splash: () => engine.splash(frame.clientWidth / 2, frame.clientHeight / 2),
    stop() {
      clearTimeout(timer)
      inputs.abort()
      frame.onload = null
      // A transição do motor pode adiar a destruição do contexto.
      try {
        const doc = frame.contentDocument
        if (doc) doc.startViewTransition = undefined
        engine?.stop()
      } finally {
        frame.remove()
      }
    }
  }
}
