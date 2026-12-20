"""4.3.3-E. Navegadores locais, sem alterar os recursos disponíveis."""
from pathlib import Path
import json
import sys
from playwright.sync_api import sync_playwright

out = Path('resultados-locais/compatibilidade-refracao')
out.mkdir(parents=True,exist_ok=True)


def test(browser, name, theme):
    p = browser.new_page(viewport=dict(width=1000,height=700))
    errors = []
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto('http://127.0.0.1:8765/'+('jade.html' if theme=='jade' else ''))
    p.evaluate('document.fonts.ready')
    assert not p.locator('canvas,iframe').count()
    support = p.evaluate("""async () => {
      const motor = await import('./vendor/underwater/adaptado/underwater.js')
      return {capture:motor.isCaptureSupported(),webgl2:!!document.createElement('canvas').getContext('webgl2')}
    }""")
    before=p.locator('header').bounding_box()
    p.keyboard.press('w')
    p.wait_for_function("""() => /execução|indisponível/.test(document.querySelector('#estado').textContent)""")
    mode='capture' if p.locator('canvas #editorial').count() else 'overlay' if p.locator('iframe').count() else 'static'
    print(name,browser.version,theme,support,mode,flush=True)
    if mode=='static':
        assert not support['webgl2']
        assert p.locator('#editorial').is_visible()
        p.locator('#tema').click()
        assert p.locator('#lago').get_attribute('data-lago') != theme
    else:
        assert support['webgl2']
        assert mode=='overlay' or support['capture']
        if mode=='overlay':
            p.frame_locator('iframe').locator('canvas').wait_for()
        assert p.locator('header').bounding_box()==before
        box=p.locator('header p').first.bounding_box()
        x,y=box['x']+3,box['y']+10
        p.mouse.move(x,y)
        p.mouse.down()
        p.mouse.move(x+155,y,steps=8)
        p.mouse.up()
        assert len(p.evaluate('getSelection().toString()'))>4
        p.evaluate("""() => {document.querySelector('a').onclick=e=>{e.preventDefault();window.linkClicked=true}}""")
        p.locator('a').click(timeout=4000)
        assert p.evaluate('window.linkClicked')
        p.mouse.click(810,520)
        p.keyboard.press('Space')
        p.locator('#tema').click(timeout=4000)
        assert p.locator('#lago').get_attribute('data-lago') != theme
        assert p.locator('#estado').text_content()=='Pausado'
        p.keyboard.press('t')
        p.wait_for_timeout(300)
        p.screenshot(path=out/f'{name}-{theme}.png')
        p.keyboard.press('Space')
        p.keyboard.press('w')
        assert p.locator('#estado').text_content()=='Cena estática'
        assert not p.locator('canvas,iframe').count()
        assert p.locator('body > main > #editorial').count()==1
        p.set_viewport_size(dict(width=320,height=400))
        pos=p.evaluate('() => {scrollTo(0,document.body.scrollHeight);return scrollY}')
        assert pos>0
        p.keyboard.press('w')
        p.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
        p.keyboard.press('w')
        assert abs(p.evaluate('scrollY')-pos)<2
        assert p.locator('#aviso').text_content()==''
        if mode=='overlay':
            p.keyboard.press('w')
            p.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
            p.frames[1].evaluate('''() => {
                const gl=document.querySelector('canvas').getContext('webgl2')
                gl.getExtension('WEBGL_lose_context').loseContext()
            }''')
            p.wait_for_function("document.querySelector('#aviso').textContent.includes('indisponível')",timeout=5000)
            assert not p.locator('iframe').count()
    assert not errors,errors
    p.close()
    return dict(browser=name,version=browser.version,theme=theme,mode=mode,**support)


with sync_playwright() as pw:
    for name in sys.argv[1:] or ['chrome','msedge','firefox']:
        browser = pw.firefox.launch() if name=='firefox' else pw.chromium.launch(channel=name)
        rows=[test(browser,name,theme) for theme in ('claro','jade')]
        (out/f'{name}.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
        browser.close()
