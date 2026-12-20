"""Diagnóstico do cardume no Chrome. Executar na raiz com servidor na porta 8765."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

url = 'http://127.0.0.1:8765/'
engine = Path('vendor/underwater/adaptado/underwater.js')
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page(viewport=dict(width=1000, height=700), device_scale_factor=1)
    page.goto(url + '?modo=overlay')
    print(browser.version)
    print(json.dumps(page.evaluate("""async code => {
      const {createPopulation}=await import('./src/fish/population.mjs')
      const {dJ,eJ}=await import(URL.createObjectURL(new Blob(
        [code,';export {dJ,eJ}'],{type:'text/javascript'})))
      const original=Math.random
      const distance=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y)
      function trial(seed,kind){
        Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296
        const sim=new dJ(1000,700,createPopulation()), pond=new eJ(1000,700,1)
        const small=sim.fish.filter(f=>f.species===1), koi=sim.fish.filter(f=>f.species===0)
        if(small.length!==35 || koi.length!==8 || sim.fish.length!==49) throw Error('população')
        const pointer={inside:false,x:0,y:0,speed:0,idle:99,fed:99}
        let nearest=0, alignment=0, isolated=0, close=0, reacted=0, recovery=null, stable=0
        // Após 30 s, acompanhar apenas a recuperação pendente por até 60 s desde o estímulo.
        for(let i=0;i<4200;i++){
          if(i>=1800 && (kind==='free' || recovery!==null)) break
          const impacts=[], wakes=[]
          if(i===600){
            const {x,y}=small[0]
            if(kind==='impact') impacts.push({x:x-20,y,strength:1.4})
            if(kind==='cursor') Object.assign(pointer,{inside:true,x:x-20,y,speed:1100,idle:0})
          }
          sim.update(1/60,i/60,pointer,impacts,[],wakes,pond)
          pond.update(1/60,i/60,pointer,impacts,wakes)
          pointer.inside=false
          if(i===600) reacted=small.filter(f=>f.flee>0).length
          let sx=0,sy=0
          for(const f of small){
            if(!Number.isFinite(f.x+f.y+f.a+f.z+f.v)) throw Error('estado inválido')
            if(i>=1800) continue
            const d=Math.min(...small.filter(g=>g!==f).map(g=>distance(f,g)))
            nearest+=d
            if(d>=90) isolated++
            if(koi.some(g=>distance(f,g)<.75*(f.L+g.L))) close++
            sx+=Math.cos(f.a)
            sy+=Math.sin(f.a)
          }
          alignment+=Math.hypot(sx,sy)/small.length
          if(i>=600 && kind!=='free' && recovery===null){
            const connected=new Set([small[0]])
            for(const f of connected) for(const g of small)
              if(distance(f,g)<90) connected.add(g)
            stable=connected.size===small.length && small.every(f=>f.flee===0) ? stable+1 : 0
            if(stable===30) recovery=+( (i-599)/60 ).toFixed(2)
          }
        }
        if((kind==='free') !== (reacted===0)) throw Error('reação inesperada')
        return {nearest:nearest/(1800*small.length),alignment:alignment/1800,isolated,close,reacted,recovery}
      }
      const out={}
      for(const kind of ['free','impact','cursor']){
        const runs=[19,83,145].map(seed=>trial(seed,kind))
        const avg=k=>runs.reduce((n,r)=>n+r[k],0)/runs.length
        out[kind]={px:+avg('nearest').toFixed(1),alignment:+avg('alignment').toFixed(3),
          isolatedPct:+(avg('isolated')/(18*35)).toFixed(2),nearKoiPct:+(avg('close')/(18*35)).toFixed(2),
          reacted:runs.map(r=>r.reacted),recovery:runs.map(r=>r.recovery)}
      }
      Math.random=original
      return out
    }""",engine.read_text(encoding='utf8')),ensure_ascii=False))
    for w,h in [(1000,700),(390,844)]:
        page.set_viewport_size(dict(width=w,height=h))
        page.reload()
        page.keyboard.press('w')
        page.wait_for_function("document.querySelector('#estado').textContent==='Em execução'")
        print(w,h,page.frames[1].evaluate("""async () => {
          const next=()=>new Promise(requestAnimationFrame)
          for(let i=0;i<20;i++) await next()
          const samples=[]
          let last=await next()
          for(let i=0;i<120;i++){
            const now=await next()
            samples.push(now-last)
            last=now
          }
          return {dpr:devicePixelRatio,mean:samples.reduce((a,b)=>a+b)/120,
            p95:samples.sort((a,b)=>a-b)[113]}
        }"""))
    browser.close()
