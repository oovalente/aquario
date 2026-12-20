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
# O caminho numérico continua disponível para medir a distribuição original.
prefix = replace_once(prefix, 'populate(J){if(this.fish=[],J<=0)return;', '''
populate(J){
  if (Array.isArray(J)) {
    this.fish = [];
    this.schoolTx = this.w * 0.56;
    this.schoolTy = this.h * 0.42;
    for (const spec of J) {
      const fish = this.spawn(spec.species);
      fish.id = spec.id;
      fish.motionSeed = fish.seed;
      fish.seed = spec.seed;
      fish.fancy = spec.fancy;
      fish.anatomy = spec.anatomy ?? 0;
      fish.veil = spec.veil && spec.fancy;
      fish.pigment = ({kohaku: 1, tancho: 2, sanke: 3, ogon: 4, platinum: 5})[spec.pigment] ?? 0;
      fish.cruise *= spec.length / fish.L;
      fish.L = spec.length;
      fish.v = fish.cruise;
      fish.x = spec.x * this.w;
      fish.y = spec.y * this.h;
      fish.a = spec.angle;
      this.pickWaypoint(fish);
    }
    return;
  }
  if(this.fish=[],J<=0)return;''')
prefix = replace_once(prefix, 'E=Z.seed*100', 'E=(Z.motionSeed??Z.seed)*100')
# O quarto componente de iC transporta pigmento, perfil e bit Butterfly sem mudar o passo.
prefix = replace_once(prefix, 'J[Y++]=K.fancy?1:0',
                      'J[Y++]=(K.veil?128:0)+16*(K.pigment??0)+2*(K.anatomy??0)+(K.fancy?1:0)')
prefix = replace_once(prefix, 'iC; // seed, amp, thrust, -',
                      'iC; // seed, amp, thrust, 128 * veil + 16 * pigment + 2 * anatomy + fancy')
prefix = replace_once(prefix, '};\n// bf: butterfly',
                      '  float shoulder, taperEnd, fan;\n};\n// bf: butterfly')
for marker, params in [('0.76, 1.42);', '0.3, 0.82, 0.36'),
                       ('0.76, 1.0);', '0.3, 0.82, 0.42'),
                       ('0.06, 0.79, 1.0);', '0.3, 0.82, 0.34'),
                       ('0.08, 0.79, 1.0);', '0.34, 0.82, 0.34')]:
    prefix = replace_once(prefix, marker, marker.replace(')', ', ' + params + ')'))
anatomy = (root.parents[1] / 'src/fish/anatomy.glsl').read_text(encoding='utf8')
anchor = 'const float BODY_END = 0.86;'
prefix = replace_once(prefix, anchor, anatomy + anchor)
prefix = replace_once(prefix, 'float hl = id > 1.5 ? 0.34 : 0.3;', 'float hl = sp.shoulder;')
prefix = replace_once(prefix, 'BODY_END - 0.04 - hl', 'sp.taperEnd - hl')
prefix = replace_once(prefix, 'koi ? (bf > 0.5 ? 0.36 : 0.42) : 0.34', 'sp.fan')
for direction, attr in [('out', 'iC'), ('in', 'vC')]:
    anchor = f'flat {direction} vec4 vC;'
    prefix = replace_once(prefix, anchor, anchor + f'\nflat {direction} float vBaseLength;')
    anchor = f'float bf = {attr}.w;\n  Sp sp = species(id, bf);'
    assign = 'vBaseLength = iA.w;\n  ' if direction == 'out' else ''
    prefix = replace_once(prefix, anchor, assign +
                          f'float bf = mod({attr}.w, 2.0);\n  Sp sp = anatomy(id, mod({attr}.w, 16.0), vBaseLength);')
# As marcas explícitas usam as coordenadas do corpo e preservam as escamas.
anchor = '    if (v >= 0.83 && v < 0.93) {'
prefix = replace_once(prefix, anchor, '    if (pigment == 3.0) col = mix(col, sumi, ink);\n    else ' + anchor.lstrip())
pigment = (root.parents[1] / 'src/fish/pigment.glsl').read_text(encoding='utf8')
anchor = '    if (v < 0.75) {\n      // kohaku'
prefix = replace_once(prefix, anchor, pigment.rstrip() + ' else ' + anchor.lstrip())
anchor = '    if (v < 0.75) {\n      float cover'
prefix = replace_once(prefix, anchor, anchor.replace('v <', 'pigment == 0.0 && v <'))
prefix = replace_once(prefix, 'float v = fract(seed * 7.31);',
                      'float pigment = floor(mod(vC.w, 128.0) / 16.0);\n'
                      '    float v = pigment >= 4.0 ? 1.0 : (pigment > 0.0 ? 0.0 : fract(seed * 7.31));')
# Perfil dourado separado da variante platinada do motor.
gold = (root.parents[1] / 'src/fish/ogon.glsl').read_text(encoding='utf8')
anchor = '    } else if (v >= 0.93) {'
prefix = replace_once(prefix, anchor, '    } else if (pigment == 4.0) {\n' + gold + anchor)
prefix = replace_once(prefix, '    finCol = white;',
                      '    finCol = pigment == 4.0 ? vec3(0.98, 0.68, 0.17) : white;')
# Véu e acabamento platinado são independentes. O bit 128 ativa a nova membrana.
fish_dir = root.parents[1] / 'src/fish'
platinum = (fish_dir / 'platinum.glsl').read_text(encoding='utf8')
anchor = '    } else if (v >= 0.93) {'
prefix = replace_once(prefix, anchor, '    } else if (pigment == 5.0) {\n' + platinum + anchor)
anchor = '    finOp = bf > 0.5 ? 0.7 : 0.82;'
prefix = replace_once(prefix, anchor, anchor + """
    if (pigment == 5.0) {
      finCol = vec3(0.63, 0.69, 0.78);
      finOp = 0.92;
    }\n""" + (fish_dir / 'harmony.glsl').read_text(encoding='utf8').rstrip())
anchor = '// A fin as a fan from its root:'
prefix = replace_once(prefix, anchor, (fish_dir / 'veil.glsl').read_text(encoding='utf8') + anchor)
anchor = '  float E = extent(s, sp, id);'
prefix = replace_once(prefix, anchor, anchor + """
  if (iC.w >= 128.0) E = max(E, 0.48 * smoothstep(0.14, 0.24, s) *
    (1.0 - smoothstep(0.69, 0.86, s)));""")
anchor = '  float ray = max(pecRay, tail * tailRay);'
prefix = replace_once(prefix, anchor, anchor + '''
  if (vC.w >= 128.0) finCol = mix(finCol, vec3(0.98, 0.99, 1.0), 0.68 * ray);''')
anchor = '  float fins = max(tail, pecs);'
prefix = replace_once(prefix, anchor, """
  if (vC.w >= 128.0) {
    drawVeil(s, y, tx, sp.tailSpan, ph, finPh, spread, roll,
             tail, tailRay, pecs, pecRay, pecAlong);
  }
""" + anchor)
body = replace_once(body, 'z=J.fish??', 'z=J.population?.length??J.fish??')
body = replace_once(body, 'Z=new dJ(q,Q,z)', 'Z=new dJ(q,Q,J.population??z)')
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
# 4.4: preservar o disco de dispersão e reservar espaço para o raio do grão.
prefix = replace_once(prefix, 'feed(J,$,Y){for(let K=0;K<Y;K++){', '''
feed(J,$,Y){
  const radius = Math.max(0, Math.min(28, this.w/2-5, this.h/2-5));
  const inset = radius + 5;
  const center = (v,size) => size < 2*inset ? size/2 : Math.max(inset,Math.min(size-inset,v));
  J = center(J,this.w);
  $ = center($,this.h);
  for(let K=0;K<Y;K++){''')
prefix = replace_once(prefix, 'Math.sqrt(Math.random())*28;this.pellets.push',
                      'Math.sqrt(Math.random())*radius;this.pellets.push')
prefix = replace_once(prefix, 'this.pellets=R.filter((X)=>X.life>0&&X.x>-20&&X.y>-20&&X.x<this.w+20&&X.y<this.h+20);', '''
// Conter a deriva depois das correntes e das colisões com folhas e outros grãos.
for (const grain of R) {
  const rx = Math.min(grain.r,this.w/2), ry = Math.min(grain.r,this.h/2);
  if (grain.x < rx || grain.x > this.w-rx) {
    grain.x = Math.max(rx,Math.min(this.w-rx,grain.x));
    grain.vx *= -0.5;
  }
  if (grain.y < ry || grain.y > this.h-ry) {
    grain.y = Math.max(ry,Math.min(this.h-ry,grain.y));
    grain.vy *= -0.5;
  }
}
this.pellets=R.filter(grain=>grain.life>0);
''')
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
  // Reinício pausado no Overlay pode anteceder o primeiro quadro.
  if (!G && !lastCounts) $J();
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
# Reacao local das carpas identificadas. Preservar o caminho original do cardume.
fright = (fish_dir / 'fright.js').read_text(encoding='utf-8-sig')
prefix = replace_once(prefix, 'class dJ', fright + '\nclass dJ')
anchor = 'let a=0,r=0,L=0,N='
prefix = replace_once(prefix, anchor, '''
if (Z.species === 0 && Z.id) {
  if (K.length || Y.inside || Z.escape)
    [d,x] = steerKoi(Z,U.fleeRadius,Y,K,R,X,p,J,d,x);
} else {
''' + anchor)
anchor = 'Z.modeT-=J;let n=0,GJ='
prefix = replace_once(prefix, anchor, '}' + anchor)
prefix = replace_once(prefix, 'Z.startleDir*1.3*', 'Z.startleDir*(Z.escapeTurn??1.3)*')
prefix = replace_once(prefix, 'K.startleDir*2*j',
                      'K.startleDir*2*j*Math.min(1,(K.escapeTurn??1.3)/1.3)')
prefix = replace_once(prefix, 'Z.turn=Z.startleDir*U.maxTurn*2',
                      'Z.turn=Z.startleDir*U.maxTurn*2*Math.min(1,(Z.escapeTurn??1.3)/1.3)')
prefix = replace_once(prefix, 'this.schoolZ:Z.zTarget)-Z.z)*J*(c?0.9:0.3)',
                      'this.schoolZ:(Z.escape?.depth??Z.zTarget))-Z.z)*J*(Z.escape?2.2:c?0.9:0.3)')
# Descartar o salto de coordenadas na entrada do ponteiro.
anchor = 'if(i.speed=i.speed*0.7+'
body = replace_once(body, anchor,
                    'i.koiSpeed=i.inside&&i.idle<0.25?(i.koiSpeed??0)*0.7+Math.min(w,6000)*0.3:0;' + anchor)
anchor = 'i.speed*=Math.pow(0.02,H)'
body = replace_once(body, anchor, anchor + ',i.koiSpeed=(i.koiSpeed??0)*Math.pow(0.02,H)')
# Distribuir os alvos antes de mover os peixes. Manter o seletor original na referencia.
feeding = (fish_dir / 'feeding.js').read_text(encoding='utf-8-sig')
prefix = replace_once(prefix, 'class dJ', feeding + '\nclass dJ')
anchor = 'let j=this.fish,R=this.w,X=this.h;'
prefix = replace_once(prefix, anchor, anchor + '''
this.foodTargets = assignKoiFood(j,M?.pellets,this.foodTargets,Y,K);
''')
anchor = 'if(Z.species===0&&M&&Z.flee<0.4){let h=-1,y=560,l=1/0;if(M.pellets.forEach'
prefix = replace_once(prefix, anchor, '''
let grain=this.foodTargets?.get(Z), foodDistance=0;
if(Z.species===0&&M&&Z.flee<0.4){
  let h=-1,y=560,l=1/0;
  if (grain) {
    h=M.pellets.indexOf(grain);
    foodDistance=y=Math.hypot(grain.x-I,grain.y-S);
  }
  if(!Z.id&&M.pellets.forEach''')
anchor = 'Z.zTarget=Math.max(0.04,Math.min(0.92,C.z)),Z.nextZ=4'
prefix = replace_once(prefix, anchor, '!grain&&(' + anchor + ')')
prefix = replace_once(prefix, 'M.suck(h,I,S,Z.z,35*J)', 'M.suck(h,I,S,Z.z,(grain?90:35)*J)')
prefix = replace_once(prefix, 'y<Z.L*0.12+C.r', 'y<Z.L*(grain?0.17:0.12)+C.r')
prefix = replace_once(prefix, 'Z.escape?2.2:c?0.9:0.3', 'Z.escape?2.2:grain?1.45:c?0.9:0.3')
anchor = 'let xJ=Math.atan2(x,d),BJ='
prefix = replace_once(prefix, anchor, 'if(grain)approachKoiFood(Z,foodDistance,J);' + anchor)
prefix = replace_once(prefix, 'Z.escape?.depth??Z.zTarget',
                      'Z.escape?.depth??grain?.z??Z.zTarget')
# Composição sobre fundo branco somente nas cenas que a solicitam.
water = (root.parents[1] / 'src/water/clear.glsl').read_text(encoding='utf8')
anchor = 'uniform float uRipples;'
prefix = replace_once(prefix, anchor, anchor + '\nuniform float uClearWater;')
anchor = '  vec3 fishS = fish.a > 0.0 ?'
prefix = replace_once(prefix, anchor, water + anchor)
prefix = replace_once(prefix, 'rgb += toSrgb(surfAdd) * 0.6;', 'rgb += reflection;')
anchor = 'Q.uniform1f(A.uRipples,W.ripples)'
prefix = replace_once(prefix, anchor, anchor + ',Q.uniform1f(A.uClearWater,W.clearWater)')
prefix = replace_once(prefix, 'SQ={depth:', 'SQ={clearWater:0,depth:')

# O comparador histórico e a referência numérica não ativam o acabamento do lago.
lighting = (fish_dir / 'lighting.glsl').read_text(encoding='utf8')
anchor = 'uniform float uShadowFloor; // px'
prefix = replace_once(prefix, anchor, 'uniform float uLakeLight;\n' + anchor)
anchor = '  vec3 c = mix(finLin + finGlow, lit, body);'
prefix = replace_once(prefix, anchor, lighting + '\n' + anchor)
anchor = 'Q.uniform1f(F.u.uShadow,0)'
prefix = replace_once(prefix, anchor, anchor + ',Q.uniform1f(F.u.uLakeLight,W.clearWater)')
# Selecionar a composição uma única vez, ao compilar a cena.
jade = (root.parents[1] / 'src/water/jade.glsl').read_text(encoding='utf8')
prefix = replace_once(prefix, 'LQ=(J)=>', 'LQ=(J,jade,editorial)=>')
prefix = replace_once(prefix, 'LQ(this.overlay)', 'LQ(this.overlay,this.params.jade,this.params.editorial)')
anchor = '${J?`\n  // Overlay mode:'
prefix = replace_once(prefix, anchor, '${J&&jade?`\n' + jade + '`:J?`\n  // Overlay mode:')
body = replace_once(body, 'let $={...SQ};', 'let $={...SQ,jade:J.jade===true,editorial:J.editorial===true};')
# 4.3.1: camada transparente somente na página editorial.
editorial = (root.parents[1] / 'src/water/editorial.glsl').read_text(encoding='utf8')
prefix = replace_once(prefix, '${J&&jade?`', '${editorial?`' + editorial + '`:J&&jade?`')
silver = (fish_dir / 'jade.glsl').read_text(encoding='utf8')
prefix = replace_once(prefix, 'NQ=`#version', 'NQ=(jade)=>`#version')
prefix = replace_once(prefix, 'fish:VJ(J,IQ,NQ)', 'fish:VJ(J,IQ,NQ(this.params.jade))')
prefix = replace_once(prefix, lighting, lighting.rstrip()[:-1] + '${jade?`' + silver + '`:""}}\n')
# Os programas alternativos pertencem ao mesmo conjunto liberado por destroy().
anchor = 'this.progs={simStep:'
prefix = replace_once(prefix, anchor, """this.progs={
  otherFish:VJ(J,IQ,NQ(!this.params.jade)),
  otherComposite:VJ(J,HJ,LQ(this.overlay,!this.params.jade,this.params.editorial)),
  simStep:""")
prefix = replace_once(prefix, 'while(this.drops.length)', 'while(!redraw && this.drops.length)')
prefix = replace_once(prefix, 'render(J,$,Y,K,V,G,M=0,j,R=0,X,q=0){',
                      'render(J,$,Y,K,V,G,M=0,j,R=0,X,q=0,redraw=false){')
body = replace_once(body, 'XJ=null,qJ=null,$J=', 'lastCounts=null,XJ=null,qJ=null,$J=')
anchor = 'j.render(FJ,TJ,PJ,U,O,F,H,T,B,I,v)'
body = replace_once(body, anchor, 'lastCounts=[O,H,B,v],'+anchor)
body = replace_once(body, 'let o={mode:V,', """let o={mode:V,
setJade(value) {
  if (!jJ || j.params.jade === value) return;
  const programs = j.progs;
  [programs.fish, programs.otherFish] = [programs.otherFish, programs.fish];
  [programs.composite, programs.otherComposite] = [programs.otherComposite, programs.composite];
  j.params.jade = value;
  if (G) {
    kJ = true;
    G.canvas.requestPaint();
    return;
  }
  // O fundo editorial muda imediatamente, inclusive se a pausa vier antes do próximo quadro.
  if ((pausedAt !== null || j.params.editorial) && lastCounts) {
    const [fish,bubbles,plants,pellets] = lastCounts;
    j.render(FJ,TJ,0,U,fish,F,bubbles,T,plants,I,pellets,true);
  }
},""")
# 4.3.3-C: a página controla os atalhos e a alimentação. A captura já recebe
# pointermove nativo e deve restaurar o documento antes de montar o Overlay.
for handler in ['p', 'GJ', 's']:
    marker = handler + '=(O)=>{if(pausedAt!==null)return;'
    body = replace_once(body, marker, marker + 'if(G&&$.editorial)return;')
body = replace_once(body, 'if(typeof O.startViewTransition', 'if(!$.editorial&&typeof O.startViewTransition')
body = replace_once(body, 'if(O&&!qJ&&typeof v.startViewTransition', 'if(!$.editorial&&O&&!qJ&&typeof v.startViewTransition')
body = replace_once(body, 'KJ(!1)},e=', 'KJ(!1);J.onCaptureError?.()},e=')
body = replace_once(body, 'j.uploadElement(G.stage),kJ=!1}catch{}if(j.hasPage)try{$J()}',
    '''j.uploadElement(G.stage),kJ=!1}catch(error){C(error);return}
    if(j.hasPage)try{
      const first = !lastCounts;
      if(pausedAt !== null && lastCounts){
        const [fish,bubbles,plants,pellets] = lastCounts;
        j.render(FJ,TJ,0,U,fish,F,bubbles,T,plants,I,pellets,true);
      }else $J();
      if(first) J.onFirstPaint?.();
    }''')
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
