    // Aquário · posições locais, do focinho (0) à raiz da cauda (0,76).
    float pigment = floor(vC.w / 16.0);
    float ink = 0.0;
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
    } else if (pigment == 3.0) {
      // Sanke · focinho claro, duas placas diagonais e duas ilhas menores.
      vec2 p = mix(vec2(s, y), vec2(sC, yC), aa * 0.55);
      p.x += 0.008 * sin(49.0 * p.y + 20.0 * s) + 0.03 * (n - 0.5);
      p.y += 0.012 * sin(35.0 * s) + 0.035 * (n - 0.5);
      float diagonal = p.x + 0.43 * p.y;
      float front = length((p - vec2(0.161, -0.008)) / vec2(0.103, 0.104));
      front = max(front, 1.0 + (diagonal - 0.219) * 14.0);
      float shoulder = length((p - vec2(0.308, 0.008)) / vec2(0.115, 0.137));
      shoulder = max(shoulder, 1.0 + (0.248 - diagonal) * 14.0);
      float back = length(vec2(p.x + 0.35 * p.y - 0.561, p.y - 0.007) / vec2(0.078, 0.083));
      float last = length((p - vec2(0.699, 0.0)) / vec2(0.038, 0.038));
      float edge = min(min(front, shoulder), min(back, last)) + 0.39 * (n - 0.5);
      hi = 1.0 - smoothstep(0.91, 1.06, edge);
      white = vec3(0.97, 0.95, 0.91);
      red *= vec3(0.94, 0.55, 0.52);

      // Acentos pretos no dorso, independentes das placas vermelhas.
      float marks = length(vec2(diagonal - 0.230, p.y - 0.024) / vec2(0.029, 0.066));
      marks = min(marks, length(vec2(diagonal - 0.246, p.y + 0.095) / vec2(0.019, 0.032)));
      marks = min(marks, length((p - vec2(0.357, 0.078)) / vec2(0.027, 0.03)));
      marks = min(marks, length(vec2(diagonal - 0.443, p.y + 0.043) / vec2(0.022, 0.042)));
      marks = min(marks, length((p - vec2(0.55, 0.034)) / vec2(0.031, 0.024)));
      marks = min(marks, length((p - vec2(0.598, -0.052)) / vec2(0.02, 0.017)));
      ink = 1.0 - smoothstep(0.78, 1.17, marks + 0.58 * (sh2.x - 0.5));
    }
