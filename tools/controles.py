"""Etapa 4.4. Conferir gestos e reinício nos dois caminhos de renderização."""
from playwright.sync_api import sync_playwright


def probe(route):
    response = route.fetch()
    marker = 'let o={mode:V,'
    assert response.text().count(marker) == 1
    route.fulfill(response=response, body=response.text().replace(marker, """
      const originalFeed = D.feed.bind(D)
      window.meals = []
      D.feed = (...args) => {meals.push(args); return originalFeed(...args)}
      window.inspectLake = () => ({
        ids: Z.fish.map(f=>f.id), drawn:lastCounts?.[0], paused:pausedAt!==null,
        time:FJ, pellets:D.pellets.length, fish:Array.from(U), jade:j.params.jade
      })
    """+marker))


def wait_scene(p, overlay, paused=False):
    status = 'Pausado' if paused else 'Em execução'
    p.wait_for_function("s=>document.querySelector('#estado').textContent===s",arg=status)
    assert p.locator('iframe,canvas').count()==1
    assert p.locator('iframe').count()==int(overlay)
    frame = p.frames[-1]
    frame.wait_for_function('inspectLake().drawn===49',timeout=4000)
    assert frame.locator('canvas').count()==1
    return frame


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    print(browser.version)
    for overlay in (False, True):
        p = browser.new_page(viewport=dict(width=1000,height=700),has_touch=True)
        errors = []
        p.on('pageerror', lambda e: errors.append(str(e)))
        p.route('**/adaptado/underwater.js',probe)
        p.goto('http://127.0.0.1:8765/'+('?modo=overlay' if overlay else ''))
        key=p.keyboard.press
        key('r')
        assert not p.locator('canvas,iframe').count()
        key('w')
        f=wait_scene(p,overlay)
        ids=f.evaluate('inspectLake().ids')
        assert len(set(ids))==49
        for target in ['h1','h2','header p','.marca','#tema']:
            p.locator(target).first.click()
        p.evaluate("()=>{document.querySelector('a').onclick=e=>e.preventDefault()}")
        p.locator('a').click()
        p.mouse.move(820,510)
        p.mouse.down()
        p.mouse.move(831,510)
        p.mouse.move(820,510)
        p.mouse.up()
        for action in ['pointercancel','blur']:
            p.mouse.down()
            p.evaluate("name=>window.dispatchEvent(new Event(name))",action)
            p.mouse.up()
        p.mouse.down()
        key('Space')
        key('Space')
        p.mouse.up()
        assert f.evaluate('meals')==[]
        p.mouse.down()
        p.mouse.move(830,510)
        p.mouse.up()
        p.touchscreen.tap(995,695)
        key('Enter')
        assert f.evaluate('meals')==[[830,510,5],[995,695,5],[500,350,5]],f.evaluate('meals')
        key('Space')
        key('r')
        f=wait_scene(p,overlay,True)
        frozen=f.evaluate('inspectLake()')
        assert frozen['paused'] and frozen['jade'] and not frozen['pellets'] and frozen['ids']==ids
        key('Enter')
        key('a')
        p.mouse.click(850,410)
        p.wait_for_timeout(200)
        assert f.evaluate('inspectLake()')==frozen and f.evaluate('meals')==[]
        key('Space')
        key('t')
        key('r')
        f=wait_scene(p,overlay)
        assert f.evaluate('inspectLake().ids')==ids and not f.evaluate('inspectLake().jade')
        p.mouse.click(810,550)
        assert f.evaluate('meals')==[[810,550,5]]
        key('w')
        assert p.locator('#estado').text_content()=='Cena estática'
        assert not p.locator('iframe,canvas').count()
        assert not errors, errors
        print('Overlay' if overlay else 'Captura','OK')
        p.close()
    browser.close()
