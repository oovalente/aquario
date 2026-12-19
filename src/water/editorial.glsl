  // A página fornece o fundo. A sombra escurece inclusive os glifos claros.
  vec3 animal = fish.a > 0.0 ? toSrgb(fish.rgb / fish.a) * fish.a : vec3(0.0);
  vec4 leaf = texture(uPlants, uv);
  vec3 plant = leaf.a > 0.0 ? toSrgb(leaf.rgb / leaf.a) * leaf.a : vec3(0.0);
  float shadow = sh * ${jade ? "0.72" : "0.40"};
  vec3 rgb = plant + animal * (1.0 - leaf.a);
  float alpha = 1.0 - (1.0 - leaf.a) * (1.0 - fish.a) * (1.0 - shadow);
  o = vec4(rgb, clamp(alpha, 0.0, 1.0));
  oB = vec4(fishHot * (1.0 - leaf.a), 1.0);
