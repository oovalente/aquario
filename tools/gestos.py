"""Sondas temporárias só na resposta HTTP do teste, sem editar a distribuição."""
from playwright.sync_api import sync_playwright

def probe(route):
    response = route.fetch()
    code = response.text().replace('let o={mode:V,', '''
    window.probe = {portions:[],eaten:0,strokes:0,drops:[],
      get grains(){return D.pellets.length}}
    for (const [obj,key,record] of [
      [D,'feed', args=>probe.portions.push(args[2])],
      [D,'eat', ()=>probe.eaten++],
      [j,'stroke', ()=>probe.strokes++],
      [j,'drop', args=>probe.drops.push(args.slice(0,2))]
    ]) {
      const original = obj[key].bind(obj)
      obj[key] = (...args)=>{record(args);return original(...args)}
    }
    let o={mode:V,''')
    route.fulfill(response=response, body=code)

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page(viewport=dict(width=1000,height=900))
    page.route('**/adaptado/underwater.js', probe)
    page.goto('http://127.0.0.1:8765/laboratorio.html')
    for active in [True,False]:
        page.set_checked('#interacao',active)
        page.click('#iniciar')
        page.wait_for_selector('#onda:enabled')
        frame = page.frames[1]
        page.wait_for_timeout(3000)
        print('gestos',active,'rastros',frame.evaluate('probe.strokes'))
        for width in [1000,740]:
            page.set_viewport_size(dict(width=width,height=900))
            page.wait_for_timeout(200)
            frame.evaluate('probe.drops=[]')
            page.click('#onda')
            assert frame.evaluate('probe.drops.some(([x,y])=>x===innerWidth/2 && y===innerHeight/2)')
        box = page.locator('iframe').bounding_box()
        page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
        page.mouse.down()
        page.wait_for_timeout(650)
        page.mouse.up()
        page.locator('#comida').press('Enter')
        assert frame.evaluate('probe.portions') == ([5,5] if active else [5])
        if active:
            frame.wait_for_function('probe.grains===0',timeout=40000)
            print('consumidos',frame.evaluate('probe.eaten'))
        page.click('#parar')
