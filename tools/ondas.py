"""Diagnóstico no Chrome com relógio e gestos repetíveis, somente na página de teste."""
from io import BytesIO
from pathlib import Path
from subprocess import check_output

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

engine = 'vendor/underwater/adaptado/underwater.js'
out = Path('resultados-locais/ondas')
out.mkdir(parents=True, exist_ok=True)


def compare(page, code, label, empty=False, jade=False, feeding=False, swap=False):
    code = code.replace('performance.now()', 'window.ms')
    code = code.replace('AJ=requestAnimationFrame(t)', 'window.frameStep=t')
    code = code.replace('let o={mode:V,', 'window.fishData=()=>Array.from(U);let o={mode:V,')
    if feeding:
        code = code.replace('let o={mode:V,', 'window.pelletData=()=>Array.from(I);let o={mode:V,')
    page.goto('http://127.0.0.1:8765/cena.html')
    page.evaluate("""async ([code,empty,jade,feeding,swap])=>{
      window.sources=[]
      const proto=WebGL2RenderingContext.prototype
      const submit=proto.shaderSource
      proto.shaderSource=function(shader,source){
        sources.push(source)
        return submit.call(this,shader,source)
      }
      const {createPopulation}=await import('./src/fish/population.mjs')
      const mod=await import(URL.createObjectURL(new Blob([code],{type:'text/javascript'})))
      let seed=19
      window.ms=1000
      Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296
      const scene = empty ? {population:[],plants:0,bubbles:0} : {population:createPopulation()}
      window.lake=mod.start({mode:'overlay',...scene,clearWater:1,jade,editorial:feeding,maxDpr:1})
      window.advance=(start,end)=>{
        for(let i=start;i<=end;i++){
          window.ms=1000+i*1000/60
          if(i>=25 && i<=48) dispatchEvent(new PointerEvent('pointermove',{
            clientX:(820-(i-25)*18)*innerWidth/1000,
            clientY:(245+(i-25)*9)*innerHeight/600}))
          if(feeding && i===16) lake.feed(innerWidth*.42,innerHeight*.46)
          if(swap && [18,43,50,90].includes(i)) lake.setJade(i===18 || i===50)
          if(i===49) lake.splash(.365*innerWidth,.525*innerHeight)
          frameStep()
        }
        return fishData()
      }
    }""",[code,empty,jade,feeding,swap])
    states, metrics = [], []
    start = 1
    for name, end in [('calma',24), ('rastro',48), ('onda',75), ('retorno',240)]:
        states.append(page.evaluate('([a,b])=>advance(a,b)',[start,end]))
        assert len(states[-1]) == (16 if empty else 784)
        start = end+1
        if feeding:
            states.append(page.evaluate('window.pelletData()'))
            continue
        png = page.screenshot(path=out / f'{label}-{name}.png')
        a = np.array(Image.open(BytesIO(png)).convert('RGB'), dtype=float)
        if jade:
            h,w = a.shape[:2]
            center = np.median(a[h//3:2*h//3,w//3:2*w//3],axis=(0,1))
            edge = np.median(np.vstack([a[:h//10],a[-h//10:]]),axis=(0,1))
            print(label,name,center,edge,flush=True)
            assert center[1] > edge[1] and center[1] > center[2] > center[0]
            continue
        gray = a.mean(axis=2)
        light = gray[(gray>=230) & (np.ptp(a,axis=2)<10)]
        pct = np.percentile(light,[10,50,90])
        print(label,name,pct.round(1),round(100*(light==255).mean(),2),flush=True)
        metrics.append(pct)
    page.evaluate('lake.stop()')
    return states, metrics


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    for width, height in [(1000,600), (390,844)]:
        page = browser.new_page(viewport=dict(width=width,height=height))
        page.on('pageerror', lambda e: print(e,flush=True))
        old, base = compare(page,check_output(['git','show','798e55e:'+engine]).decode(),f'{width}-antes')
        previous = check_output(['git','show','49a4efa:'+engine]).decode()
        updated = Path(engine).read_text(encoding='utf8')
        prior, _ = compare(page,previous,f'{width}-3.1')
        new, current = compare(page,updated,f'{width}-atual')
        sources = page.evaluate('window.sources')
        white, _ = compare(page,check_output(['git','show','83915ee:'+engine]).decode(),f'{width}-3.2')
        # O novo motor prepara também os dois programas do outro tema.
        baseline = page.evaluate('window.sources')
        assert baseline and all(shader in sources for shader in baseline), 'Shaders claros alterados'
        dark, _ = compare(page,updated,f'{width}-jade',jade=True)
        assert old == prior == white == new == dark, 'Dados dos peixes divergiram'
        for phase in ['calma','rastro','onda','retorno']:
            before, after = [np.asarray(Image.open(out / f'{width}-{v}-{phase}.png')) for v in ('3.2','atual')]
            delta = np.abs(before.astype(int)-after).max(axis=2)
            print(width, phase, 'claro 3.2', np.count_nonzero(delta), 'máximo', delta.max())
            assert delta.max() <= 1, phase
        for before, after in zip(base, current):
            assert 240 <= after[1] <= 252 and after[1] < before[1]
            assert after[2] - after[0] > before[2] - before[0]
        assert page.evaluate("getComputedStyle(document.body).backgroundColor") == 'rgb(255, 255, 255)'
        if width == 1000:
            compare(page,previous,'agua-3.1',empty=True)
            compare(page,updated,'agua-3.2',empty=True)
            for phase in ['calma','rastro','onda','retorno']:
                images = [np.asarray(Image.open(out / f'agua-{v}-{phase}.png')) for v in ('3.1','3.2')]
                # Aceitar no máximo um nível de 8 bits em até 0,01% dos pixels.
                delta = np.abs(images[0].astype(int) - images[1]).max(axis=2)
                print(phase, 'água isolada', np.count_nonzero(delta), 'máximo', delta.max())
                assert delta.max() <= 1 and np.count_nonzero(delta) <= delta.size / 10000, phase
        reference = check_output(['git','show','c2666ee:'+engine]).decode()
        steady, _ = compare(page,reference,'fixo',feeding=True)
        switched, _ = compare(page,updated,'alternado',feeding=True,swap=True)
        assert any(steady[1]) and steady == switched, 'Divergência na troca durante nado e alimentação'
        print(width, 'trocas com alimentação e impacto OK', flush=True)
        page.close()
    browser.close()
