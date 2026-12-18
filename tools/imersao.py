"""Verifica o lago imersivo no Chrome com servidor local em 8765."""
from io import BytesIO
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright


def probe(route):
    response = route.fetch()
    code = response.text().replace('let o={mode:V,', '''
    const canvas = M, gl = j.gl
    window.snapshot = () => ({
      same: canvas === document.querySelector('canvas') && gl === j.gl,
      time: FJ, water: TJ, accumulated: j.simAcc, drops: j.drops.slice(),
      fish: Array.from(U), pellets: Array.from(I), impacts: ZJ.slice()
    })
    window.portions = []
    window.impacts = 0
    const push = ZJ.push.bind(ZJ)
    ZJ.push = (...args) => { window.impacts += args.length; return push(...args) }
    const feed = D.feed.bind(D)
    D.feed = (...args) => { portions.push(args); return feed(...args) }
    let o={mode:V,''')
    route.fulfill(response=response, body=code)


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    for path, touch in [('',False),('',True),('jade.html',False),('jade.html',True)]:
        page = browser.new_page(viewport=dict(width=834, height=901),
                                has_touch=touch, reduced_motion='reduce')
        page.set_default_timeout(15000)
        page.route('**/adaptado/underwater.js', probe)
        page.goto('http://127.0.0.1:8765/' + path)
        # O Chrome compõe o realce do último toque sobre o iframe mesmo após ocultar o botão.
        page.add_style_tag(content='#instrucoes * { -webkit-tap-highlight-color: transparent }')
        assert page.evaluate('document.querySelector("img").naturalWidth > 0')
        assert not page.locator('button:not(#tema),h1,iframe').count()
        assert page.locator('#tema').is_visible()
        def switch():
            if touch:
                page.tap('#tema')
            else:
                page.keyboard.press('t')
        original = page.evaluate('document.querySelector("img").currentSrc')
        switch()
        page.wait_for_function('src => document.querySelector("img").currentSrc !== src && document.querySelector("img").naturalWidth > 0', arg=original)
        assert len(page.frames) == 1
        switch()
        assert page.evaluate('document.documentElement.scrollHeight === innerHeight')
        if touch:
            page.touchscreen.tap(200, 200)
        else:
            page.keyboard.press('w')
        page.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
        frame = page.frames[1]
        background = frame.evaluate('getComputedStyle(document.body).backgroundColor')
        assert background == ('rgb(4, 41, 34)' if path else 'rgb(255, 255, 255)')
        assert frame.evaluate('portions.length') == 0
        for w, h in [(390, 844), (1120, 640)]:
            page.set_viewport_size(dict(width=w, height=h))
            frame.wait_for_function(f'innerWidth==={w} && innerHeight==={h}')
            frame.evaluate('portions.length=0')
            if touch:
                page.touchscreen.tap(145, 311)
            else:
                page.mouse.click(145, 311, delay=700)
                page.mouse.move(55, 100)
                page.mouse.down()
                page.mouse.move(255, 240, steps=4)
                page.mouse.up()
            assert frame.evaluate('window.impacts') == 0
            assert frame.evaluate('portions') == [[145, 311, 5]], frame.evaluate('portions')
        switch()
        assert frame.evaluate('snapshot().same && portions.length === 1')
        assert page.inner_text('#estado') == 'Em execução'
        page.keyboard.press('a')
        page.keyboard.press('Enter')
        frame.evaluate('new Promise(resolve=>requestAnimationFrame(()=>resolve(true)))')
        if touch:
            page.tap('#pausa')
        else:
            page.keyboard.press('Space')
        assert page.inner_text('#estado') == 'Pausado'
        frozen = frame.evaluate('snapshot()')
        assert frozen['same'] and any(frozen['pellets'])
        canvas = frame.locator('canvas').first
        before = canvas.screenshot()
        switch()
        assert frame.evaluate('snapshot()') == frozen
        assert page.inner_text('#estado') == 'Pausado'
        assert before != canvas.screenshot()
        switch()
        assert frame.evaluate('snapshot()') == frozen
        returned = canvas.screenshot()
        diff = ImageChops.difference(Image.open(BytesIO(before)), Image.open(BytesIO(returned)))
        print(diff.getextrema(),diff.getbbox())
        assert all(high <= 1 for low,high in diff.getextrema())
        page.mouse.click(100, 100)
        assert frame.evaluate('portions.length') == 2
        page.keyboard.press('Space')
        page.keyboard.press('Enter')
        assert frame.evaluate('portions.at(-1)') == [560, 320, 5]
        if touch:
            page.tap('#alternar')
        else:
            page.keyboard.press('W')
        assert len(page.frames) == 1
        page.keyboard.press('w')
        page.keyboard.press('w')
        assert not page.locator('iframe').count()
        print('OK', path or 'index.html', 'toque' if touch else 'mouse')
        page.close()
