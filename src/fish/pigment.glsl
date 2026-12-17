    // Aquário · posições locais, do focinho (0) à raiz da cauda (0,76).
    float pigment = floor(vC.w / 16.0);
    if (pigment == 1.0) {
      // Kohaku · quatro ilhas assimétricas. A borda acompanha as escamas.
      vec2 p = mix(vec2(s, y), vec2(sC, yC), aa * 0.58);
      p.x += 0.033 * (n - 0.5) + 0.009 * sin(61.0 * p.y + 23.0 * p.x);
      p.y += 0.014 * sin(32.0 * p.x) + 0.038 * (n - 0.5);
      float cap = length((p - vec2(0.132, -0.012)) / vec2(0.100, 0.092));
      cap = min(cap, length((p - vec2(0.178, 0.045)) / vec2(0.052, 0.062)));
      float shoulder = length((p - vec2(0.345, 0.021)) / vec2(0.101, 0.119));
      float back = length((p - vec2(0.547, -0.023)) / vec2(0.081, 0.085));
      float last = length((p - vec2(0.692, 0.008)) / vec2(0.045, 0.040));
      float edge = min(min(cap, shoulder), min(back, last)) + 0.36 * (n - 0.5);
      hi = (1.0 - smoothstep(0.90, 1.06, edge)) * (1.0 - smoothstep(0.72, 0.75, s));
      red *= vec3(0.98, 0.59, 0.62);
      white = vec3(0.965, 0.945, 0.89);
    } else if (pigment == 2.0) {
      // Tancho · mesmo raio nos dois eixos da cabeça.
      float radius = length(vec2(s - 0.101, y));
      hi = 1.0 - smoothstep(0.056, 0.065, radius);
      red = vec3(0.80, 0.036, 0.044);
      white = mix(vec3(0.965, 0.954, 0.944), vec3(0.79, 0.81, 0.84),
                  smoothstep(0.36, 1.0, abs(yn)));
    }
