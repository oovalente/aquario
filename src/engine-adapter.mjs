export function mount(container, interactive, population, ready, fail, bindInput) {
  let engine, alternative, stopped = false, paused = false
  const overlay = () => mountOverlay(container, interactive, population, () => {
    if (paused) alternative.pause()
    ready()
  }, fail, bindInput)
  if (!container.hasAttribute('data-lago') ||
      new URLSearchParams(location.search).get('modo') === 'overlay') return overlay()

  const inputs = new AbortController()
  const timer = setTimeout(fallback, 12000)
  function release() {
    clearTimeout(timer)
    inputs.abort()
    engine?.stop()
    engine = null
  }
  function fallback() {
    if (stopped || alternative) return
    release()
    alternative = overlay()
  }
  async function capture() {
    const motor = await import('../vendor/underwater/adaptado/underwater.js')
    if (stopped || alternative) return
    if (!motor.isCaptureSupported()) return fallback()
    engine = motor.start({
      mode: 'capture', editorial: true, clearWater: 1, maxDpr: 1, interactive,
      jade: container.dataset.lago === 'jade', population, fish: population.length,
      onCaptureError: () => queueMicrotask(fallback),
      onFirstPaint() {
        clearTimeout(timer)
        ready()
      }
    })
    bindInput?.(window, inputs.signal)
  }
  capture().catch(fallback)
  return {
    setJade(value) { (alternative ?? engine)?.setJade(value) },
    pause() { paused = true; (alternative ?? engine)?.pause() },
    resume() { paused = false; (alternative ?? engine)?.resume() },
    feed(x = innerWidth / 2, y = innerHeight / 2) { (alternative ?? engine)?.feed(x,y) },
    splash() {
      if (alternative) alternative.splash()
      else engine?.splash(innerWidth / 2, innerHeight / 2)
    },
    stop() {
      stopped = true
      release()
      alternative?.stop()
    }
  }
}

function mountOverlay(container, interactive, population, ready, fail, bindInput) {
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
      const observer = new win.MutationObserver(() => {
        if (frame.isConnected && !canvas.isConnected) fail()
      })
      observer.observe(frame.contentDocument.documentElement, { childList:true })
      // No Firefox, a remoção voluntária do iframe também dispara webglcontextlost.
      inputs.signal.addEventListener('abort', () => {
        canvas.removeEventListener('webglcontextlost', fail)
        observer.disconnect()
      }, { once: true })
      ready()
    } catch (error) {
      console.error(error)
      fail()
    }
  }
  container.append(frame)
  return {
    setJade(jade) {
      engine?.setJade(jade)
    },
    pause: () => engine?.pause(),
    resume: () => engine?.resume(),
    feed: (x = frame.clientWidth / 2, y = frame.clientHeight / 2) => engine?.feed(x, y),
    splash: () => engine?.splash(frame.clientWidth / 2, frame.clientHeight / 2),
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
