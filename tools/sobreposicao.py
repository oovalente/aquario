"""Etapa 4.3.2. Verificar o lago transparente e a interação com o documento."""
from pathlib import Path
from io import BytesIO
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

out = Path('resultados-locais/sobreposicao')
out.mkdir(exist_ok=True, parents=True)


def probe(route):
    response = route.fetch()
    marker = 'let o={mode:V,'
    assert response.text().count(marker) == 1
    route.fulfill(response=response, body=response.text().replace(marker, """
      window.inspect = () => [D.pellets.length, i.x, i.y]
      window.calls = 0
      const feed = D.feed.bind(D)
      D.feed = (...args) => { calls++; return feed(...args) }
    """ + marker))


def pixels(data):
    return np.asarray(Image.open(BytesIO(data)).convert('RGB'),dtype=int)


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page(viewport=dict(width=1000,height=700))
    errors = []
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.route('**/adaptado/underwater.js',probe)
    page.goto('http://127.0.0.1:8765/' + '?modo=overlay')
    page.evaluate('document.fonts.ready')
    original = page.locator('header').bounding_box()
    page.keyboard.press('w')
    page.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
    frame = page.frames[1]
    frame.evaluate('async()=>{for(let i=0;i<8;i++) await new Promise(requestAnimationFrame)}')
    # Trocar e pausar antes do próximo quadro.
    page.evaluate("""() => {
      document.querySelector('#tema').click()
      dispatchEvent(new KeyboardEvent('keydown',{key:' '}))
    }""")
    assert page.inner_text('#estado') == 'Pausado'
    for name in ('jade','claro'):
        assert original == page.locator('header').bounding_box()
        data = page.screenshot(path=out / (name+'.png'))
        active = pixels(data)
        base = pixels(page.screenshot(style='iframe {visibility:hidden !important}'))
        delta = abs(active-base).max(axis=2)
        # Fundo preservado, animais visíveis sobre a coluna e sobre a área livre.
        print(name, 'mediana da diferença por pixel', np.median(delta))
        # A água ativa deve modular o fundo nas duas regiões sem encobrir a página.
        for area in (delta[80:520,160:620], delta[:,650:]):
            assert 1 <= np.median(area) <= 22
        # Verificar os glifos, sem depender da área ocupada pelas sombras móveis.
        ink = base[:,:,0] < 60 if name == 'claro' else base[:,:,0] > 200
        assert (delta[ink] < 35).mean() > 0.65
        assert (delta[80:520,160:620]>40).sum() > 500
        assert (delta[:,650:]>40).sum() > 500
        page.keyboard.press('t')
    returned = pixels(page.screenshot())
    first = pixels((out/'jade.png').read_bytes())
    assert abs(returned-first).max() <= 1
    page.keyboard.press('Space')
    box = page.locator('header p').first.bounding_box()
    x,y = int(box['x'])+3,int(box['y'])+10
    page.mouse.move(x,y)
    page.mouse.down()
    page.mouse.move(x+150,y,steps=8)
    page.mouse.up()
    assert page.evaluate('getSelection().toString().length') > 4
    assert frame.evaluate('inspect().slice(1)') == [x+150,y]
    page.locator('h1').click()
    page.locator('#tema').click()
    assert frame.evaluate('calls') == 0
    page.mouse.click(760,340)
    assert frame.evaluate('calls') == 1
    page.evaluate("() => { document.querySelector('a').onclick=e=>{e.preventDefault();window.followed=true} }")
    page.locator('a').click()
    assert page.evaluate('window.followed') and frame.evaluate('calls') == 1
    page.keyboard.press('w')
    assert not page.locator('iframe').count()
    assert not errors, errors
    print('Composição, seleção, ponteiro, link, tema e alimentação OK')
    browser.close()
