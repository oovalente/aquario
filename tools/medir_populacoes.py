"""Etapa 2.5-A. Executar sem outros testes, com o servidor local em 8765."""
import argparse
import json
import platform
from datetime import datetime
from pathlib import Path
from subprocess import check_output

from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument('--temas',action='store_true')
temas = parser.parse_args().temas
module = 'src/fish/population.mjs'
sources = [check_output(['git', 'show', rev + ':' + module]).decode()
           for rev in ('cc7884a', '9c23fa1')] + [Path(module).read_text(encoding='utf8')]
output = Path('resultados-locais') / datetime.now().strftime('%Y%m%d-%H%M%S-%f')
output.mkdir(parents=True)
print(output)
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    print(browser.version, platform.platform())
    for w, h in [(1000, 700), (390, 844)]:
        for n, jade in ([(49,False),(49,True)] if temas else [(n,False) for n in [13,15,18,49]]):
            page = browser.new_page(viewport=dict(width=w, height=h), device_scale_factor=1)
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.goto('http://127.0.0.1:8765/cena.html')
            info = page.evaluate("""async ([sources,n,jade]) => {
              const [a,b,c]=await Promise.all(sources.map(async code=>{
                const mod=await import(URL.createObjectURL(new Blob([code],{type:'text/javascript'})))
                return mod.createPopulation()
              }))
              const population = {13:a,15:b,18:[...b,...c.slice(5,8)],49:c}[n]
              if(population.length!==n || new Set(population.map(f=>f.id)).size!==n)
                throw Error('população inválida')
              let seed=19
              Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296
              window.scene=motor.start({mode:'overlay',clearWater:1,jade,fish:n,population,maxDpr:1,interactive:true})
              const gl=document.querySelector('canvas').getContext('webgl2')
              const ext=gl.getExtension('WEBGL_debug_renderer_info')
              window.gl=gl
              return {gpu:ext && gl.getParameter(ext.UNMASKED_RENDERER_WEBGL),dpr:devicePixelRatio}
            }""", [sources,n,jade])
            if n == 13 or temas:
                print(info)
            page.wait_for_timeout(3000)
            samples = page.evaluate("""async () => {
              const times=[]
              do { times.push(await new Promise(requestAnimationFrame)) }
              while(times.at(-1)-times[0]<30000)
              if(gl.isContextLost() || !gl.canvas.isConnected) throw Error('WebGL indisponível')
              return times
            }""")
            assert not errors, errors
            delta = sorted(b-a for a,b in zip(samples,samples[1:]))
            mean = sum(delta)/len(delta)
            theme = 'jade' if jade else 'claro'
            result = dict(theme=theme,size=[w,h], fish=n, fps=round(1000/mean,2), mean=round(mean,2),
                          p95=round(delta[(95*len(delta)-1)//100],2),
                          max_ms=round(delta[-1],2), over_25=sum(d>25 for d in delta),
                          over_50=sum(d>50 for d in delta), intervals=len(delta))
            print(result, flush=True)
            data = dict(result, **info, chrome=browser.version, system=platform.platform(),
                        seed=19, warmup_ms=3000, frames_ms=samples)
            (output / (f'{w}-{n}-{theme}.json' if temas else f'{w}-{n}.json')).write_text(json.dumps(data), encoding='utf8')
            page.evaluate('scene.stop()')
            page.close()
    browser.close()
