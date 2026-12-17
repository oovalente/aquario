// Aquário · membrana em coordenadas locais. A fase chega por último à ponta.
// Retorna cobertura, intensidade dos raios e distância normalizada à raiz.
vec3 veilFan(float along, float across, float span, float phase, float fan) {
  if (along < -0.06 || along > 1.06) return vec3(0.0);
  float t = clamp(along, 0.0, 1.0);
  float wave = phase - 7.0 * t;
  float width = span * (0.14 + 0.86 * pow(max(0.0, sin(2.86 * t)), 1.42));
  float mid = t * (0.19 * sin(wave) + 0.075 * sin(2.0 * wave)) * span;
  float u = (across - mid) / width;
  float fold = 8.0 * u + 0.62 * sin(wave + 3.0 * u);
  float scallop = 0.5 + 0.5 * cos(fold + fan);
  float end = 0.995 - 0.12 * u * u - 0.17 * scallop + 0.025 * sin(5.0 * u + phase);
  float edge = 1.0 + 0.12 * sin(12.0 * t + phase + u);
  // União suave das bordas laterais com a extremidade de cada dobra.
  vec2 dist = vec2((abs(u) - edge) * width, max(-along, along - min(1.0, end)) * span * 2.0);
  float d = length(max(dist + 0.018, vec2(0.0))) - 0.018 + min(max(dist.x, dist.y) + 0.018, 0.0);
  float ray = pow(abs(cos(fold * 1.9)), 7.0) * smoothstep(0.05, 0.42, t);
  float silk = 0.43 + 0.39 * scallop + 0.18 * ray;
  return vec3(aaStep(d) * silk, ray, t);
}

void drawVeil(float s, float y, float tx, float span, float ph, float finPh,
              float spread, float roll, out float tail, out float tailRay,
              out float pecs, out float pecRay, out float pecAlong) {
  vec3 veil = veilFan(tx, y, span * 0.90, ph, 3.14);
  tail = veil.x;
  tailRay = veil.y;
  float sd = y < 0.0 ? -1.0 : 1.0;
  float opening = clamp(spread - sd * roll, 0.0, 1.0);
  float t = (s - 0.235) / mix(0.36, 0.49, opening);
  float sweep = smoothstep(0.0, 0.82, t) * mix(0.08, 0.23, opening);
  float offset = abs(y) - 0.105 - sweep - 0.026 * sin(t * 5.4 + sd * 0.6);
  vec3 pec = veilFan(t, offset, 0.112, finPh + sd, 2.2);
  float pelvicT = (s - 0.49) / 0.32;
  vec3 pelvic = veilFan(pelvicT, abs(y) - 0.086 - 0.054 * sin(2.8 * pelvicT),
                        0.054, finPh + sd * 0.7, 1.2);
  vec3 fin = pec.x > pelvic.x ? pec : pelvic;
  pecs = fin.x;
  pecRay = fin.y;
  pecAlong = fin.z;
}
