// Aquário · proporções da ficha em relação à Kohaku (120 px × 0,135).
// Sp recebe meia largura, abertura e recorte da cauda, comprimento peitoral,
// início e fim da cauda, posição dos ombros, fim do afunilamento e leque peitoral.
Sp anatomy(float id, float packedShape, float baseLength) {
  float bf = mod(packedShape, 2.0);
  float profile = floor(packedShape * 0.5);
  Sp sp = species(id, bf);
  if (id >= 0.5 || profile == 0.0) return sp;

  // A largura da ficha já é final. O vértice multiplica por baseLength depois.
  float ref = 0.135 * 120.0 / baseLength;
  if (profile == 1.0) // Kohaku, ombros equilibrados e bifurcação suave
    return Sp(ref, 0.205, 0.17, 0.165, 0.76, 1.0, 0.30, 0.82, 0.42);
  if (profile == 2.0) // Tancho, flancos estreitos e peitorais finas
    return Sp(ref * 0.95, 0.185, 0.22, 0.155, 0.76, 1.0, 0.32, 0.81, 0.33);
  if (profile == 3.0) // Sanke, tronco compacto e pedúnculo exposto mais curto
    return Sp(ref * 0.98, 0.225, 0.26, 0.17, 0.735, 1.0, 0.29, 0.84, 0.41);
  if (profile == 4.0) // Ogon, cabeça cheia e cauda comum
    return Sp(ref * 1.08, 0.215, 0.19, 0.18, 0.77, 1.0, 0.26, 0.85, 0.44);
  if (profile == 5.0) { // Butterfly, preservar a extensão original do véu
    sp.W = ref * 0.95;
    sp.shoulder = 0.315;
    sp.taperEnd = 0.78;
    sp.pec = 0.30;
    sp.fan = 0.34;
  }
  return sp;
}
