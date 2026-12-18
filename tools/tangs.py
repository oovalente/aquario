"""Testa o perfil nativo dos Blue Tangs. --capturar atualiza as imagens de repouso."""
from argparse import ArgumentParser
from pathlib import Path

from playwright.sync_api import sync_playwright

parser = ArgumentParser(description=__doc__)
parser.add_argument('--capturar', action='store_true')
parser.add_argument('--jade', action='store_true', help='Usar a prévia Jade nas capturas')
args = parser.parse_args()
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page()
    url = 'http://127.0.0.1:8765/cena.html'
    page.goto(url)
    code = Path('vendor/underwater/adaptado/underwater.js').read_text(encoding='utf8')
    print(page.evaluate("""async code => {
      const {createPopulation}=await import('./src/fish/population.mjs')
      const {dJ,eJ}=await import(URL.createObjectURL(new Blob(
        [code,';export {dJ,eJ}'],{type:'text/javascript'})))
      const results=[]
      for(const fps of [30,60,120]) for(const id of createPopulation().filter(f=>f.species===2).map(f=>f.id)){
        let seed=19
        Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296
        const sim=new dJ(1000,700,createPopulation()), pond=new eJ(1000,700,1)
        const f=sim.fish.find(f=>f.id===id)
        const pointer={inside:false,x:0,y:0,speed:0,idle:99,fed:99}
        let near=0, moved=0
        for(let i=0;i<30*fps;i++){
          const waves=i===fps*5?[{x:f.x+10,y:f.y,strength:1.4}]:[]
          const wakes=[], x=f.x,y=f.y
          sim.update(1/fps,i/fps,pointer,waves,[],wakes,pond)
          pond.update(1/fps,i/fps,pointer,waves,wakes)
          moved+=Math.hypot(f.x-x,f.y-y)
          if(sim.fish.some(k=>k.species===0 && Math.hypot(f.x-k.x,f.y-k.y)<.75*(k.L+f.L))) near++
          if(waves.length && !(f.flee>0 && f.startle>0)) throw Error('impacto ignorado')
        }
        if(!(moved>f.L) || f.flee!==0 || f.startle!==0) throw Error('nado ou recuperação')
        results.push([id,fps,near])
      }
      return results
    }""",code))
    if args.capturar:
        for name,w,h in [('lago-amplo',1440,900),('lago-quadrado',834,901),
                         ('lago-retrato',450,900),('populacao',900,468)]:
            if args.jade:
                if name == 'populacao':
                    continue
                name = name.replace('lago-', 'jade-')
            page.set_viewport_size(dict(width=w,height=h))
            page.reload()
            page.evaluate("""async jade => {
              const {createPopulation}=await import('./src/fish/population.mjs')
              let seed=19
              Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296
              const scene=motor.start({mode:'overlay',clearWater:1,jade,population:createPopulation(),maxDpr:1})
              await new Promise(requestAnimationFrame)
              scene.pause()
            }""",args.jade)
            page.screenshot(path=f'assets/{name}.png')
    browser.close()
