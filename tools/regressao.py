"""Verifica a grade durante a pausa, a cópia na GPU e a recuperação de erro."""
from pathlib import Path
from playwright.sync_api import sync_playwright


def instrument(route):
    marker = 'let o={mode:V,'
    code = Path('vendor/underwater/adaptado/underwater.js').read_text(encoding='utf8')
    assert code.count(marker) == 1
    route.fulfill(content_type='text/javascript', body=code.replace(marker, """
      window.snapshot = () => j.sim.map(t=>t.tex);
      window.gl = j.gl;
      window.copies = 0;
      const copy = gl.blitFramebuffer.bind(gl);
      gl.blitFramebuffer = (...args) => {
        copy(...args);
        if (gl.getError() !== gl.NO_ERROR) throw Error('blitFramebuffer');
        copies++;
      };
      const realStop = KJ;
      KJ = (...args) => {
        realStop(...args);
        if (window.injectFailure) throw Error('teste de encerramento');
      };
    """ + marker))


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page(viewport=dict(width=1000,height=900))
    page.route('**/adaptado/underwater.js', instrument)
    page.goto('http://127.0.0.1:8765/laboratorio.html')
    page.click('#iniciar')
    page.wait_for_selector('#onda:enabled')
    frame = page.frames[1]
    page.click('#onda')
    page.click('#comida')
    page.wait_for_timeout(250)
    page.click('#pausar')
    frame.evaluate('window.old = snapshot()')
    for width in [700, 820]:
        page.set_viewport_size(dict(width=width,height=900))
        page.wait_for_timeout(300)
        assert frame.evaluate('copies===0 && old.every(t=>gl.isTexture(t))')
    page.click('#pausar')
    frame.wait_for_function('copies===2',timeout=3000)
    assert frame.evaluate('old.every(t=>!gl.isTexture(t)) && gl.getError()===gl.NO_ERROR')
    frame.evaluate('window.injectFailure=true')
    page.click('#parar')
    assert 'Falha ao encerrar' in page.locator('#estado').inner_text()
    assert len(page.frames)==1 and page.is_enabled('#iniciar')
    page.click('#iniciar')
    page.wait_for_selector('#onda:enabled')
    page.click('#parar')
    assert page.locator('#estado').inner_text() == 'Cena estática'
    print('Pausa, cópia WebGL, falha induzida e reinício OK')
