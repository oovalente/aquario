"""Reproduz as extensões da prova a partir da distribuição intacta."""
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parents[1] / 'vendor/underwater'
source = (root / 'original/underwater.js').read_bytes()
if sha256(source).hexdigest() != '138d1c60dca40ccda65ac70e41c196ba8508de8ea99393a4d6c0de4de17e7766':
    raise ValueError('Revisão inesperada. Revisar os pontos de extensão.')

prefix, body = source.decode().split('function uQ(J={}){')
# Relógio local inclui os prazos das gotas e o gesto de alimentação.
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
    if body.count(marker) != 1:
        raise ValueError(marker)
    body = body.replace(marker, marker.replace('{', '{if(pausedAt!==null)return;', 1))
anchor = 'let o={mode:V,'
assert body.count(anchor) == 1
body = body.replace(anchor, anchor + controls)
target = root / 'adaptado/underwater.js'
target.parent.mkdir(exist_ok=True)
target.write_bytes((prefix + 'function uQ(J={}){' + clock + body).encode())
