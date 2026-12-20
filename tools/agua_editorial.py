"""Etapa 4.3.2. Isolar a luz sobre o HTML e capturar o mesmo quadro nos dois temas."""
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

out = Path('resultados-locais/agua-editorial')
out.mkdir(exist_ok=True, parents=True)


def instrument(route):
    response = route.fetch()
    code = response.text().replace('performance.now()', 'window.ms')
    code = code.replace('AJ=requestAnimationFrame(t)', 'window.step=t')
    route.fulfill(response=response, body=code)


def capture(page, name, empty):
    data = page.screenshot(path=None if empty else out / f'{name}.png')
    return np.asarray(Image.open(BytesIO(data)).convert('RGB'), dtype=int)


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    for empty in (True, False):
        page = browser.new_page(viewport=dict(width=1000, height=700))
        page.route('**/adaptado/underwater.js', instrument)
        page.add_init_script("""window.ms=1000
          let seed=19
          Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296
        """)
        if empty:
            def isolate(route):
                response = route.fetch()
                code = response.text().replace('fish: population.length, population,',
                    'fish: 0, population: [], plants: 0, bubbles: 0,')
                assert code != response.text()
                route.fulfill(response=response, body=code)
            page.route('**/engine-adapter.mjs', isolate)
        page.goto('http://127.0.0.1:8765/' + '?modo=overlay')
        page.evaluate('document.fonts.ready')
        page.keyboard.press('w')
        page.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
        frame = page.frames[1]
        pixels = {}
        if empty:
            hide = page.add_style_tag(content='#lago iframe {visibility:hidden!important}')
            for theme in ('claro','jade'):
                pixels[theme] = capture(page,theme,True)
                page.keyboard.press('t')
            hide.evaluate('el=>el.remove()')
        calm = {}
        for phase, count in [('calma',24),('onda',32)]:
            if phase == 'onda':
                page.keyboard.press('a')
                page.mouse.move(640,210)
                page.mouse.move(240,165,steps=10)
            frame.evaluate("""n=>{for(let i=0;i<n;i++){ms+=1000/60;step()}}""",count)
            for theme in ('claro','jade'):
                image = capture(page,f'{theme}-{phase}',empty)
                if empty:
                    if phase == 'calma':
                        calm[theme] = image
                    else:
                        base = pixels[theme]
                        # Amostrar os centros dos glifos com a cor editorial atual.
                        red = page.locator('header p').first.evaluate(
                            'p=>parseInt(getComputedStyle(p).color.slice(4))')
                        ink = abs(base[:,:,0]-red) <= 5
                        ink[:80] = False
                        ink[510:] = False
                        ink[:,:160] = False
                        ink[:,620:] = False
                        assert ink.sum() > 1000
                        delta = abs(image-calm[theme]).max(axis=2)
                        # Verificar que a luz varia sobre letras e nas áreas sem texto.
                        column = delta[80:510,160:620]
                        print(theme,'variação > 2 em glifos e coluna',
                              round((delta[ink]>2).mean(),3),round((column>2).mean(),3))
                        assert (delta[ink]>2).mean() > 0.01 and (column>2).mean() > 0.05
                        print(theme, 'média nos glifos', image[ink].mean())
                        if theme == 'claro':
                            assert image[ink].mean() < red + 50
                        else:
                            assert image[ink].mean() > 175
                page.keyboard.press('t')
        page.close()
    browser.close()
