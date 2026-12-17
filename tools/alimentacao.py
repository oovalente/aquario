"""Compara o simulador com a Etapa 2.3.2 no Chrome, sem alterar o motor."""
from pathlib import Path
from subprocess import check_output

from playwright.sync_api import sync_playwright

engine = 'vendor/underwater/adaptado/underwater.js'
baseline = check_output(['git', 'show', 'f40ba86:' + engine]).decode()
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page()
    page.goto('http://127.0.0.1:8765/')
    print(page.evaluate("""async ([historical,...sources]) => {
      const previous=await import(URL.createObjectURL(new Blob([historical],{type:'text/javascript'})))
      const {createPopulation} = await import('./src/fish/population.mjs')
      const engines = await Promise.all(sources.map(code => import(URL.createObjectURL(
        new Blob([code, ';export {dJ,eJ}'], {type:'text/javascript'})))))
      const check = (ok, msg) => { if (!ok) throw Error(msg) }
      const originalRandom = Math.random
      function trial(engine, fps, x, y, startSeed, verify, countFish) {
        let seed = startSeed
        Math.random = () => (seed = (1664525*seed+1013904223)>>>0)/4294967296
        const sim = new engine.dJ(1000,700,countFish===13 ? previous.createPopulation() : createPopulation())
        const pond = new engine.eJ(1000,700,1)
        const p = {inside:false,x:0,y:0,speed:0,idle:99,fed:0}
        let count=0, first=Infinity, maxTargets=0
        const eat = pond.eat.bind(pond)
        pond.eat = index => { count++; first=Math.min(first,p.fed); eat(index) }
        pond.feed(x,y,5)
        for(let i=0;i<fps*15;i++){
          p.fed=i/fps
          const wakes=[]
          sim.update(1/fps,p.fed,p,[],[],wakes,pond)
          if(verify){
            const targets = sim.foodTargets ?? new Map()
            maxTargets=Math.max(maxTargets,targets.size)
            check(new Set(targets.values()).size===targets.size,'alvo duplicado')
            for(const [f,g] of targets){
              check(f.species===0 && g.delay<=0 && g.z>=0,'alvo inválido')
              check(Number.isFinite(f.v+f.x+f.y+f.z),'movimento inválido')
            }
          }
          pond.update(1/fps,p.fed,p,[],wakes)
          if(!pond.pellets.length){
            sim.update(1/fps,p.fed,p,[],[],[],pond)
            check(!sim.foodTargets,'reserva residual')
            break
          }
        }
        Math.random=originalRandom
        return {count,first,maxTargets}
      }
      const results=[]
      for (const fps of [30,60,120]){
        for (const [engine,countFish] of [[engines[0],13],[engines[1],13],[engines[1],49]]){
          const verify=engine===engines[1]
          const runs=[]
          for(const seed of [19,83,145]) for(const [x,y] of [[500,350],[250,200],[800,490]]){
            runs.push(trial(engine,fps,x,y,seed,verify,countFish))
          }
          const eaten=runs.reduce((n,r)=>n+r.count,0)
          const times=runs.map(r=>r.first).sort((a,b)=>a-b)
          if(verify){
            check(runs.every(r=>r.maxTargets>=2),'distribuição')
            check(runs.every(r=>r.count>0),'sem consumo')
          }
          // A comparação histórica pressupõe os mesmos 13 indivíduos e sorteios.
          if(verify && countFish===13){
            const before = results.at(-1)
            check(eaten>=before.eaten,'queda no consumo')
            check(times[4]<before.median,'demora na primeira mordida')
          }
          results.push({fps,countFish,verify,eaten,median:times[4]})
        }
      }
      return results
    }""", [check_output(['git','show','cc7884a:src/fish/population.mjs']).decode(), baseline, Path(engine).read_text(encoding='utf8')]))
    browser.close()
