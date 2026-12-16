"""Prova local com Playwright. Executar com o servidor na porta 8765."""
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page(viewport=dict(width=1000, height=900), reduced_motion='reduce')
    page.set_default_timeout(15000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto('http://127.0.0.1:8765/laboratorio.html')
    status = page.locator('#estado')
    assert status.inner_text() == 'Cena estática'
    cdp = page.context.new_cdp_session(page)
    cdp.send('Performance.enable')

    def start():
        page.click('#iniciar')
        page.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
        assert page.is_disabled('#iniciar')
        assert len(page.frames) == 2
        frame = page.frames[1]
        assert frame.locator('canvas').count() == 1
        return frame

    for n in range(1, 51):
        frame = start()
        page.wait_for_timeout(350)
        if n == 1:
            page.click('#onda')
            page.set_viewport_size(dict(width=860,height=820))
            page.click('#onda')
            frame.locator('canvas').evaluate("""canvas => {
              window.draws = 0
              const gl = canvas.getContext('webgl2')
              const draw = gl.drawArrays.bind(gl)
              gl.drawArrays = (...args) => { draws++; return draw(...args) }
            }""")
            page.locator('#comida').press('Enter')
            page.wait_for_timeout(400)
            page.click('#pausar')
            assert page.is_disabled('#comida')
            page.wait_for_timeout(250)
            count = frame.evaluate('draws')
            assert count > 0
            before = page.locator('#lago').screenshot()
            page.evaluate("""() => {
              for (const value of [true,false]) {
                Object.defineProperty(document,'hidden',{configurable:true,value})
                document.dispatchEvent(new Event('visibilitychange'))
              }
              delete document.hidden
            }""")
            page.wait_for_timeout(10000)
            assert before == page.locator('#lago').screenshot()
            assert frame.evaluate('draws') == count
            page.click('#pausar')
            page.wait_for_timeout(300)
            assert frame.evaluate('draws') > count
            print('pausa, visibilidade simulada e retomada OK')
        page.click('#parar')
        assert len(page.frames) == 1
        if n in (1,5,10,25,50):
            cdp.send('HeapProfiler.collectGarbage')
            print(n, {m['name']:m['value'] for m in cdp.send('Performance.getMetrics')['metrics']
                      if m['name'] in ('Documents','JSEventListeners','JSHeapUsedSize')})
    page.uncheck('#interacao')
    frame = start()
    page.click('#onda')
    frame.evaluate("document.querySelector('canvas').getContext('webgl2').getExtension('WEBGL_lose_context').loseContext()")
    page.wait_for_selector('iframe',state='detached')
    assert 'indisponível' in status.inner_text()
    page.add_init_script("HTMLCanvasElement.prototype.getContext = () => null")
    page.click('#iniciar')
    page.wait_for_function("document.querySelector('#estado').textContent.includes('indisponível')")
    assert page.is_enabled('#iniciar') and len(page.frames) == 1
    page.click('a[href="#notas"]')
    assert page.url.endswith('#notas')
    assert not errors, errors
    print('falhas e navegação OK')
