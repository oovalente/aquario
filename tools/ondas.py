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


def compare(page, code, label):
    code = code.replace('performance.now()', 'window.ms')
    code = code.replace('AJ=requestAnimationFrame(t)', 'window.frameStep=t')
    code = code.replace('let o={mode:V,', 'window.fishData=()=>Array.from(U);let o={mode:V,')
    page.goto('http://127.0.0.1:8765/cena.html')
    page.evaluate("""async code=>{
      const {createPopulation}=await import('./src/fish/population.mjs')
      const mod=await import(URL.createObjectURL(new Blob([code],{type:'text/javascript'})))
      let seed=19
      window.ms=1000
      Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296
      window.lake=mod.start({mode:'overlay',population:createPopulation(),clearWater:1,maxDpr:1})
      window.advance=(start,end)=>{
        for(let i=start;i<=end;i++){
          window.ms=1000+i*1000/60
          if(i>=25 && i<=48) dispatchEvent(new PointerEvent('pointermove',{
            clientX:(820-(i-25)*18)*innerWidth/1000,
            clientY:(245+(i-25)*9)*innerHeight/600}))
          if(i===49) lake.splash(.365*innerWidth,.525*innerHeight)
          frameStep()
        }
        return fishData()
      }
    }""",code)
    states, metrics = [], []
    start = 1
    for name, end in [('calma',24), ('rastro',48), ('onda',75), ('retorno',240)]:
        states.append(page.evaluate('([a,b])=>advance(a,b)',[start,end]))
        assert len(states[-1]) == 784
        start = end+1
        png = page.screenshot(path=out / f'{label}-{name}.png')
        a = np.array(Image.open(BytesIO(png)).convert('RGB'), dtype=float)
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
        new, current = compare(page,Path(engine).read_text(encoding='utf8'),f'{width}-atual')
        assert old == new, 'Dados dos peixes divergiram'
        for before, after in zip(base, current):
            assert 240 <= after[1] <= 252 and after[1] < before[1]
            assert after[2] - after[0] > before[2] - before[0]
        assert page.evaluate("getComputedStyle(document.body).backgroundColor") == 'rgb(255, 255, 255)'
        page.close()
    browser.close()
