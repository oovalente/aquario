  // Jade profundo. Composição opaca em sRGB sobre o relevo do mesmo lago.
  vec2 center = uv - vec2(0.48, 0.52);
  float pool = exp(-6.4 * dot(center, center));
  vec3 edge = vec3(4.0, 41.0, 34.0) / 255.0;
  vec3 middle = vec3(16.0, 87.0, 77.0) / 255.0;
  vec3 water = mix(edge, middle, pool);
  float face = dot(slope, normalize(vec2(-0.55, 0.75)));
  float relief = face / (0.085 + abs(face));
  float focus = max(0.0, caus.g - 1.0);
  float crest = focus / (0.85 + focus);
  water *= 1.0 + 0.37 * relief - 0.14 * max(0.0, 1.0 - caus.g);
  water += vec3(0.105, 0.22, 0.145) * crest;
  water *= 1.0 - 0.85 * sh;

  vec3 animal = fish.a > 0.0 ? toSrgb(fish.rgb / fish.a) * fish.a : vec3(0.0);
  vec3 rgb = water * (1.0 - fish.a) + animal * vec3(0.96, 0.97, 0.96);
  vec4 bubble = texture(uBubbles, uv + offG * 0.3);
  rgb += vec3(0.50, 0.83, 0.76) * max(0.0, bubble.b * 2.0 - bubble.a);
  vec3 highlights = vec3(0.72, 1.0, 0.84) * (0.28 * glint + 0.085 * pt);
  highlights += vec3(0.13, 0.16, 0.10) * smoothstep(1.1, 3.2, focus);
  rgb += highlights * (1.0 - 0.75 * fish.a);

  vec4 pl = texture(uPlants, uv);
  vec3 leaf = pl.a > 0.0 ? toSrgb(pl.rgb / pl.a) * pl.a : vec3(0.0);
  rgb = leaf * vec3(0.73, 0.82, 0.68) + rgb * (1.0 - pl.a);
  o = vec4(rgb, 1.0);
  oB = vec4((0.55 * fishHot + max(highlights - 0.25, 0.0)) * (1.0 - pl.a), 1.0);
