"""Integração 4.3.3-C no Chrome, servidor local na porta 8765."""
from io import BytesIO
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

out = Path('resultados-locais/refracao')
out.mkdir(parents=True, exist_ok=True)
url = 'http://127.0.0.1:8765/'


def probe(route):
    response = route.fetch()
    marker = 'let o={mode:V,'
    assert response.text().count(marker) == 1
    route.fulfill(response=response, body=response.text().replace(marker, """
      window.readLake = () => ({
        ids: Z.fish.map(f => f.id), positions: Array.from(U), time: FJ,
        same: M === document.querySelector('canvas'), error: j.gl.getError()
      })
      window.meals = []
      const feed = D.feed.bind(D)
      D.feed = (...args) => { meals.push(args); return feed(...args) }
    """ + marker))


def start(page, path):
    page.goto(url + path)
    page.evaluate('document.fonts.ready')
    assert not page.locator('iframe,canvas').count()
    page.keyboard.press('w')
    page.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    print(browser.version)
    errors = []
    for path in ('', 'jade.html'):
        p = browser.new_page(viewport=dict(width=1436, height=830))
        p.on('pageerror', lambda e: errors.append(str(e)))
        p.route('**/adaptado/underwater.js', probe)
        start(p, path)
        assert p.locator('canvas #editorial').count() == 1
        assert p.locator('#tema').bounding_box()['y'] == 30
        p.locator('#tema').click()
        p.keyboard.press('t')
        p.mouse.move(175,121)
        p.mouse.down()
        p.mouse.move(320,121,steps=6)
        p.mouse.up()
        assert 'Aquário' in p.evaluate('getSelection().toString()')
        p.mouse.click(950,600)
        p.mouse.move(410,150)
        p.mouse.move(240,165,steps=6)
        p.wait_for_timeout(200)
        p.keyboard.press('Space')
        assert p.evaluate('meals') == [[950,600,5]]
        frozen = p.evaluate('readLake()')
        ids = set(frozen['ids'])
        assert len(ids) == len(frozen['ids']) == 49
        assert sum(i.startswith('tang-') for i in ids) == 6
        assert sum(i.startswith('cardume-') for i in ids) == 35
        assert frozen['same'] and not frozen['error']
        for theme in (('jade','claro') if path else ('claro','jade')):
            p.evaluate('async()=>{for(let i=0;i<4;i++)await new Promise(requestAnimationFrame)}')
            data = p.screenshot(path=None if path else out / f'{theme}.png')
            pixel = Image.open(BytesIO(data)).getpixel((920,90))
            assert (pixel[0] < 100) == (theme == 'jade'), pixel
            assert p.evaluate('readLake()') == frozen
            p.keyboard.press('t')
        p.keyboard.press('Space')
        p.wait_for_function('t=>readLake().time>t',arg=frozen['time'])
        p.keyboard.press('w')
        assert p.locator('body > main > #editorial').count() == 1
        assert not p.locator('canvas,iframe').count()
        p.keyboard.press('w')
        p.wait_for_selector('canvas')
        p.keyboard.press('w')
        assert not p.locator('canvas,iframe').count()
        print(path or 'index.html', '49 peixes, seleção, clique, temas, pausa e reinício OK')
        p.close()

    for failure in ('ausente','erro','durante a pausa'):
        p = browser.new_page()
        p.on('pageerror', lambda e: errors.append(str(e)))
        if failure != 'durante a pausa':
            p.add_init_script('WebGL2RenderingContext.prototype.texElementSubImage2D = ' +
                              ('undefined' if failure == 'ausente' else '()=>{throw Error("teste")}'))
        start(p,'jade.html')
        if failure == 'durante a pausa':
            p.keyboard.press('Space')
            p.evaluate("""() => {
                WebGL2RenderingContext.prototype.texElementSubImage2D = ()=>{throw Error('teste')}
            }""")
            p.keyboard.press('t')
            p.frame_locator('iframe').locator('canvas').wait_for(timeout=6000)
            assert p.locator('#estado').text_content() == 'Pausado'
            assert p.locator('#lago').get_attribute('data-lago') == 'claro'
            p.keyboard.press('Space')
        assert p.locator('iframe').count() == 1 and not p.locator('canvas').count()
        p.keyboard.press('w')
        assert p.locator('body > main > #editorial').count() == 1
        print('Overlay OK',failure)
        p.close()
    assert not errors, errors
    browser.close()
