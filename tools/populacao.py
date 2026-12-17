"""Verifica os indivíduos ativos e a ordem do buffer enviado à GPU."""
from pathlib import Path
from playwright.sync_api import sync_playwright


def instrument(route):
    code = Path('vendor/underwater/adaptado/underwater.js').read_text(encoding='utf8')
    marker = 'let o={mode:V,'
    assert code.count(marker) == 1
    route.fulfill(content_type='text/javascript', body=code.replace(marker, """
      window.inspectFish = () => {
        const data = new Float32Array(U.length);
        const count = Z.write(data);
        return {
          count, size: U.length,
          rows: Z.fish.slice().sort((a,b)=>b.z-a.z).map((f,i)=>[
            f.id, f.species, f.seed, f.fancy, f.L,
            data[16*i+7], data[16*i+8], data[16*i+11], data[16*i+3]
          ])
        }
      };
    """ + marker))


def snapshot(frame):
    result = frame.evaluate('inspectFish()')
    assert result['count'] == 49 and result['size'] == 784
    roster = {}
    for key, profile, seed, fancy, length, gpu_profile, gpu_seed, shape, gpu_length in result['rows']:
        assert (profile, fancy, length) == (gpu_profile, shape % 2, gpu_length)
        assert shape // 128 == (key == "koi-05")
        model = [1,2,3,4,5,1,3,1][int(key[-2:])-1] if profile == 0 else 0
        assert shape % 128 // 16 == model
        assert shape % 16 // 2 == model
        assert abs(seed - gpu_seed) < 1e-6
        assert key not in roster
        roster[key] = (profile, seed, fancy, length)
    assert sorted(k for k, v in roster.items() if v[0] == 1) == [f'cardume-{i:02}' for i in range(1,36)]
    for i, length in enumerate([120,126,114,126,114],1):
        profile, seed, fancy, size = roster[f'koi-{i:02}']
        assert profile == 0 and size == length and fancy == (i == 5)
        low, high = [(0,.75),(.75,.83),(.83,.93),(.93,1),(.93,1)][i-1]
        assert low <= seed*7.31 % 1 < high
        if i >= 4:
            assert (seed*13.7 % 1 < .6) == (i == 4)
    assert roster['tang-01'] == (2, .31, False, 52)
    assert roster['tang-02'] == (2, .76, False, 58)
    for key, model, size in [(6,1,108),(7,3,120),(8,1,132)]:
        assert roster[f'koi-{key:02}'] == (*roster[f'koi-{model:02}'][:3], size)
    for i, size in enumerate([48,55,50,60],3):
        profile, _, fancy, length = roster[f'tang-{i:02}']
        assert (profile,fancy,length) == (2,False,size)
    return roster


with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page(viewport=dict(width=1000,height=900))
    page.route('**/adaptado/underwater.js', instrument)
    page.goto('http://127.0.0.1:8765/laboratorio.html')
    for n in range(3):
        page.click('#iniciar')
        page.wait_for_selector('#onda:enabled')
        frame = page.frames[1]
        if not n:
            expected = snapshot(frame)
        assert snapshot(frame) == expected
        page.click('#pausar')
        page.set_viewport_size(dict(width=420 if n == 0 else 1000,height=900))
        page.click('#pausar')
        page.wait_for_timeout(600)
        assert snapshot(frame) == expected
        page.click('#parar')
    # Sem população explícita, preservar o caminho de referência da Etapa 1.
    page.goto('http://127.0.0.1:8765/cena.html')
    result = page.evaluate("""() => {
      const engine = motor.start({mode:'overlay', fish:5})
      const result = inspectFish()
      engine.stop()
      return result
    }""")
    assert sorted(row[1] for row in result['rows']) == [0,1,1,1,2]
    print('49 IDs preservados em três inícios, pausas e retomadas. Referência de cinco OK.')
