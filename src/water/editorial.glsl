  // A página fornece o fundo. A sombra escurece inclusive os glifos claros.
  vec3 animal = fish.a > 0.0 ? toSrgb(fish.rgb / fish.a) * fish.a : vec3(0.0);
  vec4 leaf = texture(uPlants, uv);
  vec3 plant = leaf.a > 0.0 ? toSrgb(leaf.rgb / leaf.a) * leaf.a : vec3(0.0);
  float shadow = sh * ${jade ? "0.72" : "0.40"};
  vec3 rgb = plant + animal * (1.0 - leaf.a);
  float alpha = 1.0 - (1.0 - leaf.a) * (1.0 - fish.a) * (1.0 - shadow);
  // A inclinação vem do mesmo campo de ondas que move a superfície do lago.
  const bool dark = ${jade ? "true" : "false"};
  float face = dot(slope, normalize(vec2(-0.55, 0.75)));
  float tilt = face / (0.08 + abs(face));
  float relief = smoothstep(0.0, 0.003, length(slope));
  float focus = max(caus.g - 1.0, 0.0);
  float crest = focus / (0.85 + focus);
  float glimmer = 0.07 * smoothstep(0.025, 0.24, glint)
                + 0.04 * smoothstep(0.025, 0.24, pt);

  // As faces escuras dão contraste às cristas mesmo sobre papel branco.
  float shade = dark
    ? 0.25 * max(-tilt, 0.0) + 0.16 * max(1.0 - caus.g, 0.0)
    : 0.035 - 0.035 * tilt + 0.044 * (1.0 - caus.g) - glimmer;
  float dim = relief * clamp(shade, 0.0, dark ? 0.26 : 0.095);
  float crestLight = dark ? 0.24 * crest + 0.075 * max(tilt, 0.0) : 0.09 * crest;
  vec3 tint = dark ? vec3(0.36, 0.92, 0.72) : vec3(1.0);
  // Composição pré-multiplicada. Reduzir o brilho nos animais e nas folhas.
  float shine = min(crestLight + glimmer, dark ? 0.24 : 0.105)
              * (1.0 - 0.78 * fish.a) * (1.0 - leaf.a);
  alpha += (1.0 - alpha) * dim;
  rgb = mix(rgb, tint, shine);
  alpha += (1.0 - alpha) * shine;
  o = vec4(rgb, clamp(alpha, 0.0, 1.0));
  ${J ? "" : `
  // Na captura, a textura refratada ocupa o espaço transparente do Overlay.
  o = vec4(o.rgb + (1.0 - o.a) * toSrgb(col), 1.0);`}
  oB = vec4(fishHot * (1.0 - leaf.a), 1.0);
