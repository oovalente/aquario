"""Mede intervalos de animation frames no mesmo documento do motor."""
import json
import platform
import sys
from datetime import datetime
from pathlib import Path
from playwright.sync_api import sync_playwright

version = sys.argv[1]
if version not in ('original', 'adaptado'):
    raise SystemExit('Escolha original ou adaptado')
output = Path('resultados-locais') / datetime.now().strftime('%Y%m%d-%H%M%S-%f')
output.mkdir(parents=True)
print(output)
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page(viewport=dict(width=800, height=500), device_scale_factor=1)
    page.on('pageerror', lambda error: print(error, file=sys.stderr))
    page.goto('http://127.0.0.1:8765/')
    page.evaluate("document.body.replaceChildren()")
    gpu = page.evaluate("""async version => {
      const module = await import('/vendor/underwater/'+version+'/underwater.js')
      window.engine = module.start({mode:'overlay',fish:5,maxDpr:1,interactive:true})
      const gl = document.querySelector('canvas').getContext('webgl2')
      const ext = gl.getExtension('WEBGL_debug_renderer_info')
      return ext && gl.getParameter(ext.UNMASKED_RENDERER_WEBGL)
    }""", version)
    page.wait_for_timeout(3000)
    samples = page.evaluate("""() => new Promise(resolve => {
      const times = []
      function frame(t) {
        times.push(t)
        if(t-times[0]>=30000) resolve(times)
        else requestAnimationFrame(frame)
      }
      requestAnimationFrame(frame)
    })""")
    assert page.locator('canvas').count() == 1
    page.screenshot(path=output / f'{version}.png')
    page.evaluate('window.engine.stop()')
    delta = sorted(b-a for a,b in zip(samples,samples[1:]))
    mean = sum(delta)/len(delta)
    data = dict(version=version, chrome=browser.version, system=platform.platform(),
                gpu=gpu, fps=1000/mean, mean_ms=mean, p95_ms=delta[(95*len(delta)-1)//100])
    print(data)
    (output / f'{version}.json').write_text(
        json.dumps(dict(data, frames_ms=samples), indent=2), encoding='utf8')
