"""Etapa 2.5-A. Acompanhar ingestão, expiração e saída dos limites por até 45 s."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page()
    page.goto('http://127.0.0.1:8765/')
    code = Path('vendor/underwater/adaptado/underwater.js').read_text(encoding='utf8')
    print(page.evaluate("""async code => {
      const {createPopulation}=await import('./src/fish/population.mjs')
      const {dJ,eJ}=await import(URL.createObjectURL(new Blob(
        [code,';export {dJ,eJ}'], {type:'text/javascript'})))
      const check=(ok,msg)=>{if(!ok) throw Error(msg)}
      const results=[]
      function trial(fps,seed,x,y,portions=1){
        Math.random=()=>(seed=(1664525*seed+1013904223)>>>0)/4294967296
        const sim=new dJ(1000,700,createPopulation()), pond=new eJ(1000,700,1)
        const pointer={inside:false,x:0,y:0,speed:0,idle:99,fed:0}
        for(let n=0;n<portions;n++) pond.feed(n%2?1000-x:x,y,5)
        const total=pond.pellets.length
        const visible = g => g.x>=g.r && g.y>=g.r && g.x<=1000-g.r && g.y<=700-g.r
        check(pond.pellets.every(visible),'fora da área na distribuição')
        check(total===Math.min(60,5*portions),'limite')
        const eat=pond.eat.bind(pond)
        let eaten=0,expired=0,out=0,first15=0,first30=0,seconds=0
        pond.eat=i=>{ eaten++;eat(i) }
        for(let i=0;i<45*fps;i++){
          pointer.fed=i/fps
          const wakes=[]
          sim.update(1/fps,pointer.fed,pointer,[],[],wakes,pond)
          const left=pond.pellets.slice()
          pond.update(1/fps,pointer.fed,pointer,[],wakes)
          check(pond.pellets.every(visible),'fora da área após deriva')
          for(const g of left) if(!pond.pellets.includes(g)){
            if(g.life<=0) expired++
            else {
              check(g.x<=-20 || g.y<=-20 || g.x>=1020 || g.y>=720,'remoção inesperada')
              out++
            }
          }
          seconds=(i+1)/fps
          if(seconds<=15) first15=eaten
          if(seconds<=30) first30=eaten
          if(!pond.pellets.length) break
        }
        const remaining=pond.pellets.length
        check(total===eaten+expired+out+remaining,'contagem')
        check(!out && !remaining,'saída ou sobra')
        sim.update(1/fps,seconds,pointer,[],[],[],pond)
        if(!remaining) check(!sim.foodTargets,'reserva residual')
        return {total,first15,first30,eaten,expired,out,remaining,seconds}
      }
      for(const [name,points,steps,portions] of [
        ['referência',[[500,350],[250,200],[800,490]],[30,60,120],1],
        ['bordas',[[5,350],[995,350],[500,5],[500,695]],[60],1],
        ['cantos',[[0,0],[999,0],[0,699],[999,699]],[30,60,120],1],
        ['duas porções',[[250,350]],[60],2],
        ['14 porções',[[250,350]],[60],14]
      ]){
        const runs=[]
        for(const fps of steps) for(const seed of [19,83,145])
          for(const [x,y] of points) runs.push(trial(fps,seed,x,y,portions))
        const summary={name,trials:runs.length,maxSeconds:Math.max(...runs.map(r=>r.seconds))}
        for(const k of ['total','first15','first30','eaten','expired','out','remaining'])
          summary[k]=runs.reduce((s,r)=>s+r[k],0)
        results.push(summary)
      }
      return results
    }""",code))
    browser.close()
