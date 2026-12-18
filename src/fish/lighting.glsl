  // Aquário 3.2 — luz lateral no corpo, antes da transparência e da névoa.
  if (uLakeLight > 0.5) {
    // Normal do corpo sem a textura das escamas para um relevo contínuo.
    float facing = smoothstep(-0.25, 0.85, dot(N, Lw));
    float flank = smoothstep(0.25, 0.96, abs(yn));
    float falloff = (1.0 - facing) * (0.035 + 0.19 * flank);
    lit *= 1.0 - falloff;

    // Comprimir só os picos, mantendo a proporção entre canais do ouro.
    float peak = max(lit.r, max(lit.g, lit.b));
    float excess = max(peak - 0.82, 0.0);
    lit *= 1.0 - 0.32 * excess / (1.0 + excess);

    // Raios e raiz das nadadeiras claras sem aumentar a opacidade do véu.
    if (koi) {
      float rib = 0.10 * ray + 0.08 * (1.0 - along);
      finLin *= 1.0 - rib;
      finGlow *= 1.0 - 0.22 * ray;
    }
  }
