"""Compara o simulador com a Etapa 2.2.7 no Chrome, sem alterar o motor."""
from pathlib import Path
from subprocess import check_output

from playwright.sync_api import sync_playwright

engine = 'vendor/underwater/adaptado/underwater.js'
baseline = check_output(['git', 'show', 'f34ad3c:' + engine]).decode()
fright = check_output(['git', 'show', 'f40ba86:' + engine]).decode()
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page()
    page.goto('http://127.0.0.1:8765/')
    print(page.evaluate("""async sources => {
      const {createPopulation} = await import('./src/fish/population.mjs')
      const engines = await Promise.all(sources.map(code => import(URL.createObjectURL(
        new Blob([code, ';export {dJ,eJ}'], {type:'text/javascript'})))))
      const check = (ok, msg) => { if (!ok) throw Error(msg) }
      const originalRandom = Math.random
      function simulate(engine, frames, stimulus, index=0, fps=60) {
        let seed = 19
        Math.random = () => (seed = (1664525*seed+1013904223)>>>0)/4294967296
        const sim = new engine.dJ(1000,700,createPopulation())
        const pond = new engine.eJ(1000,700,stimulus ? 0 : 1)
        const f = sim.fish.filter(fish => fish.species === 0)[index]
        if (stimulus) {
          sim.fish = [f]
          Object.assign(f,{x:500,y:350,a:0,z:.45,zTarget:.45,nextZ:99,wpT:99,tx:900,ty:350})
        }
        const result = []
        for(let i=0;i<frames;i++){
          const pointer = {inside:false,x:-10000,y:-10000,speed:0,idle:99,fed:99}
          const impacts = stimulus?.(i,pointer,f) ?? []
          const wakes = []
          sim.update(1/fps,i/fps,pointer,impacts,[],wakes,pond)
          pond.update(1/fps,i/fps,pointer,impacts,wakes)
          if(stimulus) result.push(structuredClone(f))
          else {
            const data = new Float32Array(sim.fish.length*16)
            check(sim.write(data)===49,'populacao')
            result.push(data)
          }
        }
        Math.random = originalRandom
        return result
      }
      const [old,current,previous] = engines
      const ref = simulate(old,3600)
      check(ref[0].some(Boolean),'buffer vazio')
      simulate(current,3600).forEach((frame,i) =>
        check(frame.every((x,j)=>x===ref[i][j]),'nado alterado '+i))
      const cursor = (speed,idle=0,fed=99) => (i,p,f) => {
        Object.assign(p,{inside:true,x:f.x+30,y:f.y+10,speed,idle,fed})
      }
      const peak = (engine,v,idle) => simulate(engine,1,cursor(v,idle))[0].flee
      check(peak(current,0,3)===0 && peak(current,80,0)===0,'cursor calmo')
      check(peak(current,1100,0)>0.5,'cursor veloz')
      check(simulate(current,1,cursor(1100,0,1))[0].flee===0,'protecao ao alimentar')
      const splash = strength => i => i ? [] : [{x:520,y:350,strength}]
      for (const fps of [30,60,120]) for (let index=0;index<8;index++) {
        const run = simulate(current,6*fps,splash(1.4),index,fps)
        const before = simulate(previous,6*fps,splash(1.4),index,fps)
        check(JSON.stringify(run)===JSON.stringify(before),'susto alterado')
        const mild = simulate(current,fps,splash(0.5),index,fps)
        const maxZ = frames => Math.max(...frames.map(f=>f.z))
        check(run[0].flee>mild[0].flee && maxZ(run)>maxZ(mild),'intensidade')
        check(run[fps].x<500,'afastamento '+index+' '+fps+' '+run[fps].x)
        const end = run.at(-1)
        check(!end.escape && !end.startle && !end.flee && end.zTarget===.45 &&
          end.z<maxZ(run),'recuperacao')
        const edge = simulate(current,1,(i,p,f)=>{
          f.x=f.y=10
          return [{x:20,y:20,strength:1.4}]
        },index,fps)[0]
        check(edge.escape.x>0 && edge.escape.y>0,'canto')
        const repeated = simulate(current,fps,splashRepeated,index,fps)
        function splashRepeated(){return [{x:500,y:350,strength:1.4}]}
        check(repeated.filter(f=>f.escape?.age===1/fps).length===1,'repeticao')
      }
      return engines.slice(0,2).map(e=>({parado:peak(e,0,3),lento:peak(e,80,0),rapido:peak(e,1100,0)}))
    }""", [baseline, Path(engine).read_text(encoding='utf8'), fright]))
    browser.close()
