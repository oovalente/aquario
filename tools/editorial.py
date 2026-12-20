"""Valida a página editorial sem necessidade do servidor do portfólio."""
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path('resultados-locais/editorial')
out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    for path, theme in [('index.html','claro'), ('jade.html','jade')]:
        page = browser.new_page(reduced_motion='reduce')
        errors, requests = [], []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.on('request', lambda req: requests.append(req.url))
        page.goto('http://127.0.0.1:8765/' + path)
        page.evaluate('document.fonts.ready')
        assert page.evaluate('Array.from(document.fonts,f=>f.status)') == ['loaded']*2
        assert page.get_by_role('button').count() == 1
        assert page.locator('a').get_attribute('href') == 'http://127.0.0.1:4173/'
        assert page.locator('dt').all_text_contents() == ['W', 'Espaço', 'Clique']
        for w,h in [(1920,911),(1436,830),(1774,887),(1000,700),(390,844),(320,568)]:
            page.set_viewport_size(dict(width=w,height=h))
            assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
            assert page.evaluate('getComputedStyle(document.body).backgroundColor') == (
                'rgb(255, 255, 255)' if theme=='claro' else 'rgb(4, 41, 34)')
            assert not page.locator('iframe,canvas,img').count()
            rows = page.locator('dt').evaluate_all('els => els.map(e => e.getBoundingClientRect())')
            assert all(a['left'] == b['left'] and a['bottom'] <= b['top']
                       for a,b in zip(rows,rows[1:])), (theme,w,rows)
            if w in (1920,1436):
                bottom = page.locator('dl').evaluate('e=>e.getBoundingClientRect().bottom')
                print(theme, w, bottom)
                assert bottom <= h/2
            assert page.inner_text('#destino') == ('Jade' if theme == 'claro' else 'Claro')
            page.screenshot(path=out / f'{theme}-{w}.png',full_page=True)
            page.locator('#tema').click()
            assert page.locator('#lago').get_attribute('data-lago') != theme
            page.keyboard.press('t')
            assert page.locator('#lago').get_attribute('data-lago') == theme
        assert not any('cena.html' in url or 'underwater.js' in url for url in requests)
        page.set_viewport_size(dict(width=320,height=400))
        page.evaluate('scrollTo(0,document.body.scrollHeight)')
        pos = page.evaluate('scrollY')
        assert pos > 0
        page.keyboard.press('w')
        page.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
        assert page.locator('#editorial').is_visible() and page.locator('iframe,canvas').is_visible()
        page.keyboard.press('w')
        assert page.locator('h1').is_visible() and page.evaluate('scrollY') == pos
        assert not errors, errors
        print(theme, 'OK')
        page.close()
    browser.close()
