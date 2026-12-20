"""Etapa 4.6. Requer Aquário em 8765 e case do portfólio local em 4173."""
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path('resultados-locais/conjunta')
out.mkdir(parents=True, exist_ok=True)
project = 'http://127.0.0.1:4173/projetos/aquario/'


def instrument(route):
    response = route.fetch()
    marker = 'let o={mode:V,'
    assert response.text().count(marker) == 1
    route.fulfill(response=response, body=response.text().replace(marker, """
      const feed = D.feed.bind(D)
      window.meals = []
      D.feed = (...args) => { meals.push(args); return feed(...args) }
      window.snapshot = () => ({
        fish: Array.from(U), ids: Z.fish.map(f=>f.id), time:FJ, jade:j.params.jade,
        paused:pausedAt!==null, mode:V, glError:j.gl.getError()
      })
    """ + marker))


def status(page, value):
    page.wait_for_function("s=>document.querySelector('#estado').textContent===s",
                           arg=value, timeout=15000)


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    print('Chrome', browser.version)
    for w,h in [(1774,887),(390,844)]:
        mobile = w==390
        for theme,path in [('branco','index.html'),('jade','jade.html')]:
            p = browser.new_page(viewport=dict(width=w,height=h), device_scale_factor=1,
                                 is_mobile=mobile, has_touch=mobile)
            errors = []
            p.on('pageerror', lambda e: errors.append(str(e)))
            p.route('**/adaptado/underwater.js',instrument)
            p.goto('http://127.0.0.1:8765/'+path)
            p.evaluate('document.fonts.ready')
            original = p.url
            menu = p.locator('#comando')
            def action(name,key):
                if mobile:
                    menu.select_option(name)
                else:
                    p.keyboard.press(key)

            status(p,'Cena estática')
            assert menu.is_visible()==mobile
            assert not p.locator('canvas,iframe').count()
            before = p.locator('header').bounding_box()
            p.screenshot(path=out/f'{w}-{theme}-repouso.png')
            action('iniciar','w')
            status(p,'Em execução')
            assert p.locator('canvas #editorial').count()==1
            assert p.locator('header').bounding_box()==before
            p.wait_for_timeout(1000)
            p.screenshot(path=out/f'{w}-{theme}-ativo.png')
            if mobile:
                p.locator('h1').tap()
                p.locator('#tema').tap()
                p.locator('#tema').tap()
            else:
                box=p.locator('header p').first.bounding_box()
                p.mouse.move(box['x']+2,box['y']+12)
                p.mouse.down()
                p.mouse.move(box['x']+150,box['y']+12,steps=8)
                p.mouse.up()
                assert len(p.evaluate('getSelection().toString()'))>4
                p.locator('h1').click()
                p.locator('#tema').click()
                p.locator('#tema').click()
            assert p.evaluate('meals')==[]
            action('pausa','Space')
            status(p,'Pausado')
            frozen=p.evaluate('snapshot()')
            assert frozen['paused'] and frozen['jade']==(theme=='jade') and not frozen['glError']
            assert len(set(frozen['ids']))==49 and frozen['mode']=='capture'
            link=p.get_by_role('link',name='Ver projeto')
            with p.expect_popup(timeout=7000) as opened:
                if mobile:
                    link.tap()
                else:
                    link.click()
            tab=opened.value
            tab.wait_for_load_state()
            assert tab.url==project and tab.title()=='Aquário — Valentim'
            assert tab.evaluate('window.opener===null')
            tab.close()
            assert p.url==original and p.evaluate('snapshot()')==frozen
            assert p.evaluate('meals')==[]
            action('pausa','Space')
            status(p,'Em execução')
            if mobile:
                p.touchscreen.tap(w-12,h-12)
            else:
                p.mouse.click(w-12,h-12)
            assert p.evaluate('meals')==[[w-12,h-12,5]]
            action('encerrar','w')
            status(p,'Cena estática')
            assert not p.locator('canvas,iframe').count()
            assert p.locator('header').bounding_box()==before and not errors,errors
            print(w,theme,'OK',flush=True)
            p.close()
    browser.close()
