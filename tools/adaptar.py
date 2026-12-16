"""Reproduz as extensões da prova a partir da distribuição intacta."""
from hashlib import sha256
from pathlib import Path
import argparse
from tempfile import TemporaryDirectory

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true', help='Comparar sem substituir a cópia versionada')
args = parser.parse_args()


def replace_once(text, marker, replacement):
    if text.count(marker) != 1:
        raise ValueError(f'Ponto de extensão ausente ou ambíguo: {marker}')
    return text.replace(marker, replacement)

root = Path(__file__).resolve().parents[1] / 'vendor/underwater'
source = (root / 'original/underwater.js').read_bytes()
if sha256(source).hexdigest() != '138d1c60dca40ccda65ac70e41c196ba8508de8ea99393a4d6c0de4de17e7766':
    raise ValueError('Revisão inesperada. Revisar os pontos de extensão.')

prefix, body = source.decode().split('function uQ(J={}){')
# Manter o par de texturas anterior até copiar altura e velocidade na GPU.
prefix = replace_once(prefix, 'for(let U of this.sim)this.freeTarget(U);',
                      'const previous = this.sim;')
prefix = replace_once(prefix, 'this.surface=this.target(V,G,!0);', '''
this.surface=this.target(V,G,!0);
previous.forEach((src, index) => {
  K.bindFramebuffer(K.READ_FRAMEBUFFER, src.fbo);
  K.bindFramebuffer(K.DRAW_FRAMEBUFFER, this.sim[index].fbo);
  K.blitFramebuffer(0,0,src.w,src.h, 0,0,V,G, K.COLOR_BUFFER_BIT,K.NEAREST);
  K.bindFramebuffer(K.FRAMEBUFFER, null);
  this.freeTarget(src);
});
''')
# O canvas mantém a última imagem durante a pausa. Aplicar só o tamanho final.
prefix = replace_once(prefix, 'this.gridCount=U.length}}uploadElement',
                      'this.gridCount=U.length}K.bindTexture(K.TEXTURE_2D,null)}uploadElement')
body = replace_once(body, 'g=new ResizeObserver(()=>{let{clientWidth',
                    'resizeScene=()=>{if(pausedAt!==null)return;let{clientWidth')
body = replace_once(body, 'if(q=O,Q=H,f=B,j.resize', '''
for (const point of [...D.pellets, ...N, ...ZJ]) {
  point.x *= O/q;
  point.y *= H/Q;
}
if(q=O,Q=H,f=B,j.resize''')
body = replace_once(body, 'catch{}});g.observe(M)',
                    'catch{}},g=new ResizeObserver(resizeScene);g.observe(M)')
# Relógio local inclui os prazos das gotas e o gesto de alimentação.
if body.count('performance.now()') != 8:
    raise ValueError('Revisar relógios da simulação')
body = body.replace('performance.now()', 'clock()')
clock = """
let pausedAt = null, elapsedPause = 0;
const clock = () => (pausedAt ?? performance.now()) - elapsedPause;
"""
controls = """
pause() {
  if (!jJ || pausedAt !== null) return;
  pausedAt = performance.now();
  cancelAnimationFrame(AJ);
  b = null;
  MJ();
},
resume() {
  if (!jJ || pausedAt === null) return;
  elapsedPause += performance.now() - pausedAt;
  pausedAt = null;
  resizeScene();
  bJ = clock();
  AJ = requestAnimationFrame(t);
},
feed(x,y) {
  if (jJ && pausedAt === null) L(x,y,5);
},
"""
for marker in ('d=(O)=>{let H=clock()', 'p=(O)=>{if(!X)', 'GJ=(O)=>{if(!X',
               's=(O)=>{if(!X)', 'xJ=()=>{let O=G?', 't=()=>{if(!jJ)return;AJ=',
               'splash(O,H,B=1){n('):
    body = replace_once(body, marker, marker.replace('{', '{if(pausedAt!==null)return;', 1))
anchor = 'let o={mode:V,'
body = replace_once(body, anchor, anchor + controls)
target = root / 'adaptado/underwater.js'
generated = (prefix + 'function uQ(J={}){' + clock + body).encode()
if args.check:
    with TemporaryDirectory() as directory:
        candidate = Path(directory) / target.name
        candidate.write_bytes(generated)
        if candidate.read_bytes() != target.read_bytes():
            raise SystemExit('A adaptação versionada diverge do gerador')
        print(sha256(generated).hexdigest())
else:
    target.parent.mkdir(exist_ok=True)
    target.write_bytes(generated)
