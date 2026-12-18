"""Etapa 3.5. Inspeção exclusiva da página de teste, servidor local na porta 8765."""
from pathlib import Path
from playwright.sync_api import sync_playwright

url = 'http://127.0.0.1:8765/'
out = Path('resultados-locais/temas')
out.mkdir(parents=True, exist_ok=True)


def instrument(route):
    response = route.fetch()
    marker = 'let o={mode:V,'
    code = response.text()
    assert code.count(marker) == 1
    route.fulfill(response=response, body=code.replace(marker, """
    window.checkTheme = fn => {
      const gl = j.gl, sim = j.sim[0], previous = j.params.jade
      const record = () => JSON.stringify([FJ,TJ,PJ,pausedAt,j.simAcc,j.drops,ZJ,N,
        Z.fish.map(f=>[f.id,f.x,f.y,f.z,f.a,f.v,f.phase,f.finPhase,f.startle]),D.pellets])
      function water(){
        const saved = gl.getParameter(gl.READ_FRAMEBUFFER_BINDING)
        gl.bindFramebuffer(gl.READ_FRAMEBUFFER,sim.fbo)
        const pixels = j.halfFloat ? new Float32Array(sim.w*sim.h*4) : new Uint8Array(sim.w*sim.h*4)
        gl.readPixels(0,0,sim.w,sim.h,gl.RGBA,j.halfFloat?gl.FLOAT:gl.UNSIGNED_BYTE,pixels)
        gl.bindFramebuffer(gl.READ_FRAMEBUFFER,saved)
        if(gl.getError() !== gl.NO_ERROR) throw Error("Falha na leitura das ondas")
        return pixels
      }
      const state = record(), before = water()
      fn()
      const after = water()
      return {
        ids:new Set(Z.fish.map(f=>f.id)).size, food:D.pellets.length,
        changed:j.params.jade!==previous, paused:pausedAt!==null,
        same:state===record() && j.gl===gl && sim===j.sim[0] && before.every((x,i)=>x===after[i]),
        wave:before.some((x,i)=>i%4===0 && x!==0)
      }
    }
    """ + marker))


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page(viewport=dict(width=1000,height=700))
    page.route('**/adaptado/underwater.js', instrument)
    page.goto(url)
    page.keyboard.press('w')
    page.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
    frame = page.frames[1]
    for paused in (False, True):
        page.keyboard.press('Enter')
        page.keyboard.press('a')
        frame.evaluate('async()=>{for(let i=0;i<4;i++) await new Promise(requestAnimationFrame)}')
        if paused:
            page.keyboard.press('Space')
        for theme in ('jade','claro'):
            result = frame.evaluate("checkTheme(()=>parent.document.getElementById('tema').click())")
            print(theme, result)
            assert result['ids']==49 and result['food'] and result['paused']==paused
            assert result['changed'] and result['same'] and result['wave']
            if paused:
                page.screenshot(path=out / f'pausa-{theme}.png')
    page.close()
    for path in ('','jade.html'):
        page = browser.new_page(reduced_motion='reduce')
        page.add_init_script("""const get=HTMLCanvasElement.prototype.getContext
          HTMLCanvasElement.prototype.getContext=function(type,...args){
            return type==='webgl2'?null:get.call(this,type,...args)
          }""")
        page.goto(url+path)
        page.keyboard.press('w')
        page.wait_for_function("document.querySelector('#estado').textContent.includes('indisponível')")
        assert not page.locator('iframe').count()
        page.keyboard.press('t')
        name = 'lago-' if path else 'jade-'
        page.wait_for_function("name=>{const i=document.querySelector('img');return i.currentSrc.includes(name)&&i.naturalWidth>0}",arg=name)
        print(path or 'index.html','alternativa estática OK')
        page.close()
    browser.close()
