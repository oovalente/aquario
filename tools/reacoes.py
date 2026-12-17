"""Validação conjunta no Chrome. O servidor do Aquário deve estar na porta 8765."""
from pathlib import Path
from subprocess import check_output

from playwright.sync_api import sync_playwright

engine = 'vendor/underwater/adaptado/underwater.js'
before = check_output(['git', 'show', 'bbc663d:' + engine]).decode()
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page()
    page.goto('http://127.0.0.1:8765/')
    print(page.evaluate("""async sources => {
      const {createPopulation} = await import('./src/fish/population.mjs')
      const engines = await Promise.all(sources.map(code => import(URL.createObjectURL(
        new Blob([code, ';export {dJ,eJ}'], {type:'text/javascript'})))))
      const check = (ok, msg) => { if (!ok) throw Error(msg) }
      const original = Math.random
      function trial(engine, index, fps, scenario) {
        let seed = 19
        Math.random = () => (seed = (1664525*seed+1013904223)>>>0)/4294967296
        const sim = new engine.dJ(1000,700,createPopulation())
        const pond = new engine.eJ(1000,700,0)
        const f = sim.fish.filter(fish => fish.species === 0)[index]
        sim.fish = [f]
        Object.assign(f,{x:500,y:350,a:0,z:.5,zTarget:.5,nextZ:30,wpT:30,tx:900,ty:350})
        pond.feed(640,350,1)
        const grain = pond.pellets[0]
        Object.assign(grain,{delay:0,z:.5,x:640,y:350,float:25,vx:0,vy:0})
        let eaten=0, resumed=0
        const eat = pond.eat.bind(pond)
        pond.eat = i => { eaten++; eat(i) }
        const p={inside:false,x:0,y:0,speed:0,idle:99,fed:0}
        function step(i, impacts=[]) {
          const wakes=[]
          sim.update(1/fps,i/fps,p,impacts,[],wakes,pond)
          pond.update(1/fps,i/fps,p,impacts,wakes)
        }
        step(0)
        check(sim.foodTargets.get(f)===grain,'sem alvo inicial')
        if(scenario==='bite'){
          grain.x=f.x+Math.cos(f.a)*f.L*.38
          grain.y=f.y+Math.sin(f.a)*f.L*.38
        }
        if(scenario==='cursor'){
          Object.assign(p,{inside:true,speed:1100,idle:0,x:f.x+20,y:f.y,fed:4.99})
          step(1)
          check(!f.flee && sim.foodTargets.get(f)===grain,'proteção do clique')
          p.fed=5
          step(2)
          check(f.flee>.4,'cursor após proteção')
          return
        }
        step(1,[{x:f.x+20,y:f.y,strength:1.4}])
        check(f.flee>.4 && f.escape,'impacto ignorado')
        if(scenario==='bite') return eaten
        check(!sim.foodTargets?.has(f),'reserva no impacto')
        if(scenario==='gone') pond.pellets.length=0
        for(let i=2;i<=fps*15;i++){
          const fleeing=f.flee>=.4
          step(i)
          const target=sim.foodTargets?.get(f)
          if(fleeing) check(!target && !eaten,'busca durante fuga')
          if(scenario==='gone') check(!target && !eaten,'alvo fantasma')
          if(target && !resumed) resumed=(i-1)/fps
          if(eaten) break
        }
        check(!f.escape && f.flee===0,'fuga persistente')
        if(scenario==='stay') check(resumed && eaten===1,'sem retomada '+index+' '+fps)
        return resumed
      }
      function group(engine,fps){
        let seed=42
        Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296
        const sim=new engine.dJ(1000,700,createPopulation())
        const pond=new engine.eJ(1000,700,1)
        pond.feed(500,350,5)
        let hits=0, bites=0
        const eat=pond.eat.bind(pond)
        pond.eat=i=>{bites++;eat(i)}
        for(let i=0;i<fps*15;i++){
          const p={inside:false,x:0,y:0,speed:0,idle:99,fed:i/fps}
          const wakes=[], impacts=[]
          const victim=i===fps ? sim.foodTargets.keys().next().value : null
          if(victim) impacts.push({x:victim.x+20,y:victim.y,strength:1.4})
          sim.update(1/fps,i/fps,p,impacts,[],wakes,pond)
          if(victim){
            check(victim.escape && !sim.foodTargets.has(victim),'reserva em grupo')
            hits++
          }
          const targets=sim.foodTargets ?? new Map()
          check(new Set(targets.values()).size===targets.size,'reserva duplicada')
          pond.update(1/fps,i/fps,p,impacts,wakes)
        }
        check(hits===1 && bites>0,'grupo sem impacto ou consumo')
        return bites
      }
      const [old,current]=engines
      let prior=0, now=0
      const times=[]
      for(const fps of [30,60,120]) for(let index=0;index<8;index++){
        prior+=trial(old,index,fps,'bite')
        now+=trial(current,index,fps,'bite')
        times.push(trial(current,index,fps,'stay'))
        trial(current,index,fps,'gone')
        trial(current,index,fps,'cursor')
      }
      const groupBites=[30,60,120].map(fps=>group(current,fps))
      Math.random=original
      check(now===0,'mordida simultânea ao susto')
      return {prior,now,groupBites,min:Math.min(...times),max:Math.max(...times)}
    }""", [before, Path(engine).read_text(encoding='utf8')]))
    browser.close()
