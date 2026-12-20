"""4.3.3-E. Medir desenhos do motor, sem executar outros testes em paralelo."""
import json
import platform
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path('resultados-locais/desempenho-refracao')
out.mkdir(parents=True, exist_ok=True)


def instrument(route):
    response = route.fetch()
    marker = 'let o={mode:V,'
    assert response.text().count(marker) == 1
    route.fulfill(response=response, body=response.text().replace(marker, """
      const render = j.render.bind(j)
      window.measure = () => new Promise(resolve => {
        const times = []
        j.render = (...args) => {
          render(...args)
          const now = performance.now()
          times.push(now)
          if (now-times[0] >= 30000) {
            j.render = render
            const gl = j.gl, ext = gl.getExtension('WEBGL_debug_renderer_info')
            resolve({times, mode:V, jade:j.params.jade, fish:Z.fish.length,
                     gpu:ext && gl.getParameter(ext.UNMASKED_RENDERER_WEBGL),
                     error:gl.getError(), size:[M.width,M.height]})
          }
        }
      })
    """ + marker))


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    for w,h in [(1000,700),(390,844)]:
        for theme, path in [('claro',''),('jade','jade.html')]:
            for mode in (['capture','overlay'] if theme=='claro' else ['overlay','capture']):
                p = browser.new_page(viewport=dict(width=w,height=h),device_scale_factor=1)
                errors = []
                p.on('pageerror', lambda e: errors.append(str(e)))
                p.route('**/adaptado/underwater.js',instrument)
                p.add_init_script("""let seed=19
                  Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296""")
                p.goto('http://127.0.0.1:8765/'+path+('?modo=overlay' if mode=='overlay' else ''))
                p.keyboard.press('w')
                p.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
                frame = p.main_frame if mode=='capture' else p.frames[1]
                p.wait_for_timeout(3000)
                p.evaluate("""() => {
                  for (const [ms,key] of [[3000,'a'],[10000,'Enter'],[18000,'a'],[25000,'Enter']])
                    setTimeout(()=>window.dispatchEvent(new KeyboardEvent('keydown',{key})),ms)
                }""")
                data = frame.evaluate("""()=>Promise.race([measure(),new Promise((_,reject)=>
                    setTimeout(()=>reject(Error('Tempo excedido')),40000))])""")
                assert not errors and data['mode']==mode and data['fish']==49 and not data['error'],errors
                assert data['size']==[w,h] and data['jade']==(theme=='jade')
                times=data.pop('times')
                dt=[round(b-a,3) for a,b in zip(times,times[1:])]
                data.update(chrome=browser.version,system=platform.platform(),
                            draws_s=round(1000*len(dt)/sum(dt),2),
                            mean_ms=round(sum(dt)/len(dt),2),
                            p95_ms=sorted(dt)[(95*len(dt)-1)//100],
                            over_50_ms=sum(t>50 for t in dt))
                print(data,flush=True)
                file=out/f'{w}-{theme}-{mode}.json'
                file.write_text(json.dumps(dict(data,intervals_ms=dt)),encoding='utf8')
                p.close()
    browser.close()
