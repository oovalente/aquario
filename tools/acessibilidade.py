"""4.5. Chrome local. Toque emulado e inspeção semântica sem leitor de tela."""
import json
import math
from tempfile import TemporaryDirectory
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path('resultados-locais/acessibilidade')
out.mkdir(parents=True,exist_ok=True)


def contrast(a,b):
    def luminance(rgb):
        values=[int(n)/255 for n in rgb[4:-1].split(',')]
        linear=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in values]
        return sum(c*v for c,v in zip([.2126,.7152,.0722],linear))
    x,y=sorted([luminance(a),luminance(b)])
    return (y+.05)/(x+.05)


def layout(p,touch):
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    items=p.locator('a,#tema,#comando').evaluate_all("""nodes=>nodes.filter(n=>n.offsetWidth)
      .map(n=>[n.id,n.offsetWidth,n.offsetHeight])""")
    assert len(items)==(3 if touch else 2)
    for name,w,h in items:
        assert w>=44 and (h>=44 or (not touch and not name)), items
    assert p.locator('dt').first.is_visible()!=touch
    assert p.locator('#tema').bounding_box()['x']>p.locator('.marca').bounding_box()['x']+32


def status(p,value):
    p.wait_for_function("s=>document.querySelector('#estado').textContent===s",arg=value,timeout=10000)


with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome')
    print(browser.version,flush=True)
    for theme,path in [('claro',''),('jade','jade.html')]:
        for touch,overlay in [(False,False),(True,False),(True,True)]:
            p=browser.new_page(has_touch=touch,is_mobile=touch,reduced_motion='reduce',
                               viewport={'width':390,'height':844},device_scale_factor=1)
            errors=[]
            p.on('pageerror',lambda exc: errors.append(str(exc)))
            p.goto('http://127.0.0.1:8765/'+path+('?modo=overlay' if overlay else ''))
            p.evaluate('document.fonts.ready')
            assert p.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches")
            assert not p.locator('canvas,iframe').count()
            tree=p.locator('body').aria_snapshot()
            for text in ('main "Aquário"','Ver projeto','status: Cena estática','Enter alimenta'):
                assert text in tree,tree
            if touch:
                assert 'combobox "Ações do lago"' in tree
            bg,colors=p.evaluate("""[getComputedStyle(document.body).backgroundColor,
                ['h1','header p','section','a','#tema','#comando'].map(s=>{
                  const style=getComputedStyle(document.querySelector(s))
                  return [style.color,style.borderBottomColor]})]""")
            ratios=[contrast(c,bg) for c,_ in colors]
            border=min(contrast(line,bg) for _,line in (colors[-2:] if touch else colors[-2:-1]))
            assert min(ratios)>=4.5 and border>=3
            print(theme,touch,'mínimos texto e borda',round(min(ratios),2),round(border,2),flush=True)
            for w,h in [(320,400),(360,740),(390,844),(640,400),(768,1024),(844,390),(1024,768),(1025,768),(1436,830)]:
                p.set_viewport_size({'width':w,'height':h})
                layout(p,touch and w<=1024)
                if touch and not overlay and w==390:
                    p.screenshot(path=out/f'{theme}-toque.png')
                if w in (320,390,640):
                    style=p.add_style_tag(content='html {font-size:200%}')
                    layout(p,touch and w<=1024)
                    style.evaluate('s=>s.remove()')
            if not touch:
                for selector in ['a','#tema']:
                    p.keyboard.press('Tab')
                    assert p.locator(selector).evaluate("n=>n.matches(':focus-visible') && getComputedStyle(n).outlineWidth==='2px'")
                p.keyboard.press('Enter')
                assert p.locator('#lago').get_attribute('data-lago')!=theme
                p.keyboard.press('Space')
                assert p.locator('#lago').get_attribute('data-lago')==theme
                assert not p.locator('iframe,canvas').count()
            else:
                p.set_viewport_size(dict(width=390,height=844))
                menu=p.get_by_role('combobox')
                menu.select_option('iniciar')
                status(p,'Em execução')
                assert p.locator('iframe').count()==int(overlay)
                assert 'main "Aquário"' in p.locator('body').aria_snapshot()
                # Uma rolagem tátil sobre o conteúdo deve mover o documento ou o scroller.
                p.set_viewport_size(dict(width=320,height=400))
                cdp=p.context.new_cdp_session(p)
                for y in range(340,80,-20):
                    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart' if y==340 else 'touchMove',
                             'touchPoints':[dict(x=110,y=y)]})
                cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
                p.wait_for_function("()=> (document.querySelector('[data-underwater=scroller]') || document.scrollingElement).scrollTop > 20",timeout=4000)
                p.set_viewport_size(dict(width=390,height=844))
                menu.select_option('alimentar')
                menu.select_option('agitar')
                menu.select_option('pausa')
                status(p,'Pausado')
                assert p.locator('option[value=alimentar]').is_disabled()
                assert p.locator('option[value=agitar]').is_disabled()
                menu.select_option('reiniciar')
                status(p,'Pausado')
                if not overlay:
                    p.screenshot(path=out/f'{theme}-pausa.png')
                menu.select_option('pausa')
                status(p,'Em execução')
                menu.select_option('encerrar')
                status(p,'Cena estática')
                assert not p.locator('canvas,iframe').count()
            assert not errors,errors
            p.close()
    browser.close()

    # Chrome armazena o zoom do site em passos logarítmicos. Perfil descartável.
    with TemporaryDirectory(ignore_cleanup_errors=True) as root:
        profile=Path(root)/'Default'
        profile.mkdir()
        zoom=math.log(2)/math.log(1.2)
        prefs={'partition':{'per_host_zoom_levels':{'x':{'127.0.0.1':zoom}}}}
        (profile/'Preferences').write_text(json.dumps(prefs),encoding='utf8')
        context=pw.chromium.launch_persistent_context(root,channel='chrome',no_viewport=True,
                  args=['--window-size=1280,800','--force-device-scale-factor=1'])
        p=context.pages[0]
        for theme,path in [('claro',''),('jade','jade.html')]:
            p.goto('http://127.0.0.1:8765/'+path+('?modo=overlay' if overlay else ''))
            p.evaluate('document.fonts.ready')
            print('Zoom',p.evaluate('[devicePixelRatio,innerWidth,innerHeight]'))
            assert p.evaluate('devicePixelRatio===2 && innerWidth<=640')
            layout(p,False)
            p.screenshot(path=out/f'{theme}-zoom.png',full_page=True)
            p.keyboard.press('w')
            status(p,'Em execução')
            p.locator('#tema').click()
            assert p.locator('#lago').get_attribute('data-lago')!=theme
            p.keyboard.press('w')
            status(p,'Cena estática')
        context.close()
