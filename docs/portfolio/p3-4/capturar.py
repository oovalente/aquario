"""Prova I04. Execute com o Aquário servido na porta 8765."""
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path(__file__).resolve().parent


def instrument(route):
    response = route.fetch()
    js = response.text()
    changes = {
        'Math.min(0.05,(O-bJ)/1000)': '1/60',
        'let t=()=>{if(pausedAt': 'let frameNumber=0;let t=()=>{if(pausedAt',
        'try{if(fJ(),G)': '''try{
          if(++frameNumber===30) n(485,145,1);
          if(fJ(),G)''',
        'j.render(FJ,TJ,PJ,U,O,F,H,T,B,I,v),PJ=0': '''j.render(FJ,TJ,PJ,U,O,F,H,T,B,I,v),PJ=0;
          if(frameNumber===48){
            o.pause();
            window.sample={mode:V,fish:O,time:FJ,data:Array.from(U),error:j.gl.getError()};
          }''',
    }
    for marker, replacement in changes.items():
        assert js.count(marker) == 1, marker
        js = js.replace(marker, replacement)
    route.fulfill(response=response,body=js)


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    print(browser.version)
    reference = None
    for theme,path in [('branco',''),('jade','jade.html')]:
        for mode in ('overlay','capture'):
            page = browser.new_page(viewport=dict(width=1440,height=810), device_scale_factor=1)
            page.add_init_script('''let seed=123;
              Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)''')
            page.route('**/adaptado/underwater.js',instrument)
            page.goto('http://127.0.0.1:8765/'+path+('?modo=overlay' if mode=='overlay' else ''))
            page.evaluate('document.fonts.ready')
            page.keyboard.press('w')
            page.wait_for_function('''()=>!!(window.sample || document.querySelector("iframe")?.contentWindow.sample)''',timeout=12000)
            sample = page.frames[-1].evaluate('window.sample')
            assert sample['mode']==mode and sample['fish']==49 and sample['error']==0
            assert page.locator('canvas #editorial').count()==int(mode=='capture')
            state = (sample['time'],sample['data'],page.locator('#descricao').bounding_box())
            print(theme,mode,state[0],state[2],flush=True)
            if reference is None:
                reference = state
            assert state==reference
            page.screenshot(path=out/f'{theme}-{mode}.png',clip=dict(x=118,y=10,width=720,height=288))
            page.close()
    browser.close()
