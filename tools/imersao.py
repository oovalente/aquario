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
        page.goto('http://127.0.0.1:8765/' + path + '?modo=overlay')
        # Isolar o realce de toque do Chrome na comparação dos pixels do lago.
        page.add_style_tag(content='#tema { -webkit-tap-highlight-color: transparent }')
        assert page.locator('h1').inner_text() == 'Aquário'
        assert not page.locator('button:not(#tema),iframe,canvas,img').count()
        assert page.locator('#tema').is_visible()
        def switch():
            if touch:
                page.tap('#tema')
            else:
                page.keyboard.press('t')
        original = page.title()
        switch()
        assert page.title() != original and len(page.frames) == 1
        switch()
        assert page.title() == original
        page.keyboard.press('w')
        page.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
        frame = page.frames[1]
        background = frame.evaluate('getComputedStyle(document.body).backgroundColor')
        assert background == 'rgba(0, 0, 0, 0)'
        assert frame.evaluate('portions.length') == 0
        for w, h in [(390, 844), (1120, 640)]:
            page.set_viewport_size(dict(width=w, height=h))
            frame.wait_for_function(f'innerWidth==={w} && innerHeight==={h}')
            frame.evaluate('portions.length=0')
            if touch:
                page.touchscreen.tap(w-50, h-50)
            else:
                page.mouse.click(w-50, h-50, delay=700)
                page.mouse.move(w-140, h-115)
                page.mouse.down()
                page.mouse.move(w-80, h-88, steps=4)
                page.mouse.up()
            assert frame.evaluate('window.impacts') == 0
            assert frame.evaluate('portions') == [[w-50, h-50, 5]], frame.evaluate('portions')
        switch()
        assert frame.evaluate('snapshot().same && portions.length === 1')
        assert page.inner_text('#estado') == 'Em execução'
        page.keyboard.press('a')
        page.keyboard.press('Enter')
        frame.wait_for_function('portions.length === 2 && snapshot().pellets.some(Boolean)')
        page.keyboard.press('Space')
        assert page.inner_text('#estado') == 'Pausado'
        frozen = frame.evaluate('snapshot()')
        assert frozen['same'] and any(frozen['pellets'])
        before = page.screenshot()
        switch()
        assert frame.evaluate('snapshot()') == frozen
        assert page.inner_text('#estado') == 'Pausado'
        assert before != page.screenshot()
        switch()
        assert frame.evaluate('snapshot()') == frozen
        returned = page.screenshot()
        diff = ImageChops.difference(Image.open(BytesIO(before)), Image.open(BytesIO(returned)))
        print(diff.getextrema(),diff.getbbox())
        assert all(high <= 1 for low,high in diff.getextrema())
        page.mouse.click(100, 100)
        assert frame.evaluate('portions.length') == 2
        page.keyboard.press('Space')
        page.keyboard.press('Enter')
        assert frame.evaluate('portions.at(-1)') == [560, 320, 5]
        page.keyboard.press('W')
        assert page.locator('h1').is_visible()
        assert len(page.frames) == 1
        page.keyboard.press('w')
        page.keyboard.press('w')
        assert not page.locator('iframe').count()
        print('OK', path or 'index.html', 'toque' if touch else 'mouse')
        page.close()
