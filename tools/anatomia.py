"""Mede o tronco sem nadadeiras na GPU, antes de perspectiva e rasterização."""
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page()
    page.goto('http://127.0.0.1:8765/cena.html')
    results = page.evaluate("""async () => {
      const {createPopulation} = await import('./src/fish/population.mjs')
      const source = await (await fetch('./vendor/underwater/adaptado/underwater.js')).text()
      const shape = source.slice(source.indexOf('struct Sp {'), source.indexOf('float extent('))
      const gl = document.createElement('canvas').getContext('webgl2')
      const program = gl.createProgram()
      function attach(type, code) {
        const shader = gl.createShader(type)
        gl.shaderSource(shader, '#version 300 es\\nprecision highp float;\\n' + code)
        gl.compileShader(shader)
        if (!gl.getShaderParameter(shader,gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(shader))
        gl.attachShader(program, shader)
      }
      attach(gl.VERTEX_SHADER, shape + `
        uniform vec2 config;
        out float widthPx;
        void main() {
          Sp sp = anatomy(0.0, config.x, config.y);
          widthPx = bodyW(float(gl_VertexID)/1000.0, sp, 0.0) * config.y * 2.0;
          gl_Position = vec4(0.,0.,0.,1.);
        }`)
      attach(gl.FRAGMENT_SHADER, 'out vec4 o; void main(){o=vec4(1.);}')
      gl.transformFeedbackVaryings(program, ['widthPx'], gl.INTERLEAVED_ATTRIBS)
      gl.linkProgram(program)
      if (!gl.getProgramParameter(program,gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(program))
      gl.useProgram(program)
      gl.enable(gl.RASTERIZER_DISCARD)
      const target = gl.TRANSFORM_FEEDBACK_BUFFER
      const samples = new Float32Array(861)
      gl.bindBufferBase(target, 0, gl.createBuffer())
      gl.bufferData(target, samples.byteLength, gl.STREAM_READ)
      return createPopulation().filter(f => f.species === 0).map(f => {
        gl.uniform2f(gl.getUniformLocation(program,'config'), f.anatomy*2 + Number(f.fancy), f.length)
        gl.beginTransformFeedback(gl.POINTS)
        gl.drawArrays(gl.POINTS, 0, samples.length)
        gl.endTransformFeedback()
        gl.getBufferSubData(target, 0, samples)
        const width = Math.max(...samples)
        return [f.id, f.length, width, samples.indexOf(width)]
      })
    }""")
    targets = [(120, 1, 300), (126, .95, 320), (114, .98, 290),
               (126, 1.08, 260), (114, .95, 315),
               (108, 1, 300), (120, .98, 290), (132, 1, 300)]
    for i, (fish, target) in enumerate(zip(results, targets, strict=True), 1):
        key, length, width, shoulder = fish
        print(key, length, round(width, 3), shoulder)
        assert key == f'koi-{i:02}' and length == target[0]
        assert abs(width - 32.4 * target[1]) < .001 and shoulder == target[2]
