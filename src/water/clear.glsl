  // Aquário 3.1-B: cobertura da água sobre o branco, em espaço de tela.
  vec3 reflection = toSrgb(surfAdd) * 0.6;
  if (uClearWater > 0.5) {
    // Usar o relevo já simulado, sem alterar a refração ou a altura da onda.
    float face = dot(slope, normalize(vec2(-0.55, 0.75)));
    float tilt = face / (0.075 + abs(face));
    // Uma superfície plana não deve deixar um véu fixo sobre o fundo.
    float relief = smoothstep(0.0, 0.003, length(slope));
    float shade = 0.032 - 0.032 * tilt;

    // 3.1-C: a concentração de luz já calculada pelo motor destaca as cristas.
    float focus = clamp(caus.g - 1.0, -0.65, 1.5);
    float caustic = focus * uCaustics * 0.22;
    float sparkle = 0.048 * smoothstep(0.035, 0.24, glint)
                  + 0.028 * smoothstep(0.02, 0.24, pt);

    // Conservar a sombra original e reservar o branco para as cristas.
    vec3 shadow = min(vec3(1.0), vec3(m) + addS + reflection);
    // Manter a penumbra onde o reflexo clarearia toda a sombra projetada.
    shadow = min(shadow, vec3(1.0 - 0.22 * sh));
    float opacity = relief * clamp(shade - caustic - sparkle, 0.0, 0.095);
    vec3 water = shadow * (1.0 - opacity * vec3(1.0, 0.99, 0.93));
    m = min(water.r, min(water.g, water.b));
    addS = water - m;
    reflection *= fish.a;
  }
