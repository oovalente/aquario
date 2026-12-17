"""Captura as poses no Chrome. Sem argumentos, verifica a referência existente."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

EVIDENCE = Path('docs/evidencias')
FUNDOS = {'branco': '#ffffff', 'jade': '#103f38'}
POSES = {'reta': 0, 'curva': 1.0}


def instrument(route, version):
    response = route.fetch()
    code = response.text()
    if version != '2.2.7':
        switch = 'const bool harmonize = true;'
        if code.count(switch) != 1:
            raise RuntimeError('Revisar a reprodução dos acabamentos anteriores')
        code = code.replace(switch, 'const bool harmonize = false;')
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


def capture(browser, version):
    page = browser.new_page(viewport=dict(width=180, height=230), device_scale_factor=1)
    page.route('**/adaptado/underwater.js', lambda route: instrument(route, version))
    page.goto('http://127.0.0.1:8765/cena.html')
    roster = page.evaluate("""async version => {
      const anterior = version === '2.2.1'
      const { createPopulation } = await import('./src/fish/population.mjs')
      const population = createPopulation().filter(f => f.species === 0).slice(0, 5)
      const pigments = {
        '2.2.1': [], '2.2.2': [], '2.2.3': ['kohaku', 'tancho'],
        '2.2.4': ['kohaku', 'tancho', 'sanke'],
        '2.2.5': ['kohaku', 'tancho', 'sanke', 'ogon'],
      }
      for (const fish of population) {
        if (pigments[version]) delete fish.veil
        if (pigments[version] && !pigments[version].includes(fish.pigment)) delete fish.pigment
      }
      if (anterior) for (const fish of population) delete fish.anatomy
      const engine = motor.start({mode:'overlay', population, fish:population.length,
        maxDpr:1, interactive:false, plants:0, bubbles:0})
      engine.pause()
      return population.map(({id,variety,seed,length,fancy,anatomy,pigment,veil}) => {
        const profile = {id,variety,seed,length,fancy}
        if (!anterior) profile.anatomy = anatomy
        if (pigment) profile.pigment = pigment
        if (veil) profile.veil = veil
        return profile
      })
    }""", version)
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
    history = parser.add_mutually_exclusive_group()
    history.add_argument('--anterior', dest='version', action='store_const', const='2.2.1')
    history.add_argument('--anatomia', dest='version', action='store_const', const='2.2.2')
    history.add_argument('--kohaku-tancho', dest='version', action='store_const', const='2.2.3')
    history.add_argument('--sanke', dest='version', action='store_const', const='2.2.4')
    history.add_argument('--ogon', dest='version', action='store_const', const='2.2.5')
    history.add_argument('--butterfly', dest='version', action='store_const', const='2.2.6')
    args = parser.parse_args()
    version = args.version or '2.2.7'
    base = EVIDENCE / ('carpas-' + version)
    with sync_playwright() as pw:
        chrome = pw.chromium.launch(channel='chrome')
        print('Chrome', chrome.version)
        files = capture(chrome, version)
    # Conferir os indivíduos inalterados contra a última série que os registrou.
    references = {
        '2.2.6': {'koi-01': '2.2.3', 'koi-02': '2.2.3', 'koi-03': '2.2.4', 'koi-04': '2.2.5'},
        '2.2.5': {'koi-01': '2.2.3', 'koi-02': '2.2.3', 'koi-03': '2.2.4', 'koi-05': '2.2.2'},
        '2.2.3': {'koi-03': '2.2.2', 'koi-04': '2.2.2', 'koi-05': '2.2.2'},
        '2.2.4': {'koi-01': '2.2.3', 'koi-02': '2.2.3', 'koi-04': '2.2.2', 'koi-05': '2.2.2'},
    }
    for name in list(files):
        reference = references.get(version, {}).get(name[:6])
        if reference and files.pop(name) != (EVIDENCE / ('carpas-' + reference) / name).read_bytes():
            raise SystemExit('Mudança fora do escopo: ' + name)
    if args.saida:
        args.saida.mkdir(parents=True, exist_ok=False)
        for name, data in files.items():
            (args.saida / name).write_bytes(data)
    else:
        changes = []
        for name, data in files.items():
            expected = (base / name).read_bytes()
            if name.endswith('.json'):
                expected = expected.replace(b'\r\n', b'\n')
            if expected != data:
                changes.append(name)
        if changes:
            raise SystemExit('Diferenças de arquivos, conferir ambiente e imagens: '+', '.join(changes))
    print('20 capturas e 5 perfis OK')
