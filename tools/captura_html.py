"""Prova isolada 4.3.3-B. Executar com o servidor local na porta 8765."""
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path('resultados-locais/captura-html')
out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    print('Chrome', browser.version)
    for theme, path in [('claro', 'index.html'), ('jade', 'jade.html')]:
        page = browser.new_page(viewport={'width': 1436, 'height': 830})
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto('http://127.0.0.1:8765/' + path)
        page.evaluate('document.fonts.ready')
        supported = page.evaluate("""async () => {
            window.motor = await import('./vendor/underwater/original/underwater.js')
            window.article = document.querySelector('#editorial')
            window.mainNode = article.parentNode
            return motor.isCaptureSupported()
        }""")
        assert not page.locator('iframe,canvas').count()
        if not supported:
            raise SystemExit('API indisponível, captura não validada')
        def geometry():
            return page.locator('.marca,h1,header p,header a,dt,#tema').evaluate_all(
                'nodes => nodes.map(n => {const r=n.getBoundingClientRect(); return [r.x,r.y,r.width,r.height]})')
        before = geometry()
        page.screenshot(path=out / f'{theme}-antes.png')
        page.evaluate("""async () => {
            const proto = WebGL2RenderingContext.prototype
            const upload = proto.texElementSubImage2D
            window.uploads = 0
            proto.texElementSubImage2D = function(...args) {
                const result = upload.apply(this, args)
                if (args.some(el => el instanceof Element && el.contains(article))) {
                    window.gl = this
                    uploads++
                }
                return result
            }
            window.demo = await motor.start({mode:'capture', maxDpr:1})
        }""")
        page.wait_for_function('uploads > 0', timeout=8000)
        assert page.evaluate('gl.canvas.contains(article) && !gl.isContextLost()')
        during = geometry()
        assert before[:-1] == during[:-1]
        print(theme, 'deslocamento inicial do botão (px)', during[-1][1]-before[-1][1])
        # Conter a margem superior do artigo no próprio main durante a prova.
        count = page.evaluate('uploads')
        style = page.add_style_tag(content='main {display: flow-root}')
        assert geometry() == before, geometry()
        page.wait_for_function('n => uploads > n', arg=count, timeout=5000)
        page.evaluate('demo.splash(340,165)')
        page.wait_for_timeout(350)
        page.screenshot(path=out / f'{theme}-onda.png')
        assert page.evaluate('gl.getError()') == 0
        page.mouse.move(175, 121)
        page.mouse.down()
        page.mouse.move(300, 121, steps=8)
        page.mouse.up()
        assert 'Aquário' in page.evaluate('getSelection().toString()')
        style.evaluate('node => node.remove()')
        page.evaluate('demo.stop()')
        page.wait_for_function('article.parentNode === mainNode && mainNode.parentNode === document.body', timeout=3000)
        assert not page.locator('canvas,iframe').count()
        assert geometry() == before
        page.locator('#tema').click()
        assert page.locator('#lago').get_attribute('data-lago') != theme
        assert not errors, errors
        print(theme, 'captura, alinhamento, seleção e restauração OK')
        page.close()
    browser.close()
