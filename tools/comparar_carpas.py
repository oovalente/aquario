"""Captura as poses no Chrome. Sem argumentos, verifica a referência existente."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = Path('docs/evidencias/carpas-2.2.2')
FUNDOS = {'branco': '#ffffff', 'jade': '#103f38'}
POSES = {'reta': 0, 'curva': 1.0}


def instrument(route):
    response = route.fetch()
    code = response.text()
    marker = 'let o={mode:V,'
    if code.count(marker) != 1:
        raise RuntimeError('Revisar o ponto de captura do motor adaptado')
    # Apenas a resposta do navegador de teste recebe acesso ao desenho de um quadro.
    route.fulfill(response=response, body=code.replace(marker, """
    window.pose = (id, bend) => {
      const fish = Z.fish.find(f => f.id === id)
      Object.assign(fish, {x:90, y:80, a:-Math.PI/2, z:.5, bend,
        phase:0, thrust:0, roll:0, pitch:0, pec:.8, finPhase:0, startle:0})
      const index = Z.fish.slice().sort((a,b)=>b.z-a.z).indexOf(fish)
      Z.write(U)
      const row = U.slice(index*16, index*16+16)
      row[9] = 0 // sem oscilação da coluna nas duas poses
      j.render(1,0,0,row,1,F,0,T,0,I,0)
      if (row[8] !== Math.fround(fish.seed) || row[3] !== fish.L)
        throw Error('Perfil inesperado no desenho')
    }
    """ + marker))


def capture(browser, anterior=False):
    page = browser.new_page(viewport=dict(width=180, height=230), device_scale_factor=1)
    page.route('**/adaptado/underwater.js', instrument)
    page.goto('http://127.0.0.1:8765/cena.html')
    roster = page.evaluate("""async anterior => {
      const { createPopulation } = await import('./src/fish/population.mjs')
      const population = createPopulation().filter(f => f.species === 0)
      if (anterior) for (const fish of population) delete fish.anatomy
      const engine = motor.start({mode:'overlay', population, fish:population.length,
        maxDpr:1, interactive:false, plants:0, bubbles:0})
      engine.pause()
      return population.map(({id,variety,seed,length,fancy,anatomy}) => {
        const profile = {id,variety,seed,length,fancy}
        if (!anterior) profile.anatomy = anatomy
        return profile
      })
    }""", anterior)
    if [f['id'] for f in roster] != [f'koi-{i:02}' for i in range(1, 6)]:
        raise ValueError('Elenco inesperado')
    files = {'perfis.json': (json.dumps(roster, ensure_ascii=False, indent=2)+'\n').encode()}
    for fish in roster:
        for pose, bend in POSES.items():
            for name, color in FUNDOS.items():
                page.evaluate("""([id,bend,color]) => {
                    document.body.style.background = color
                    pose(id,bend)
                }""", [fish['id'], bend, color])
                files[f"{fish['id']}-{name}-{pose}.png"] = page.screenshot()
    page.close()
    return files


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--saida', type=Path, help='Gravar em diretório novo')
    parser.add_argument('--anterior', action='store_true', help='Reproduzir a anatomia da Etapa 2.2.1')
    args = parser.parse_args()
    if args.anterior:
        BASE = BASE.with_name('carpas-2.2.1')
    with sync_playwright() as pw:
        chrome = pw.chromium.launch(channel='chrome')
        print('Chrome', chrome.version)
        files = capture(chrome, args.anterior)
    if args.saida:
        args.saida.mkdir(parents=True, exist_ok=False)
        for name, data in files.items():
            (args.saida / name).write_bytes(data)
    else:
        changes = []
        for name, data in files.items():
            expected = (BASE / name).read_bytes()
            if name.endswith('.json'):
                expected = expected.replace(b'\r\n', b'\n')
            if expected != data:
                changes.append(name)
        if changes:
            raise SystemExit('Diferenças de arquivos, conferir ambiente e imagens: '+', '.join(changes))
    print('20 capturas e 5 perfis OK')
