    // Aquário · acabamento comum aos cinco perfis individuais.
    const bool harmonize = true;
    if (harmonize && pigment > 0.0) {
      // Modelar os flancos sem desenhar uma linha sobre a silhueta.
      float sideShade = smoothstep(0.54, 1.0, abs(yn));
      col *= 1.0 - 0.065 * sideShade;
      if (pigment <= 3.0) {
        // Membrana neutra com reflexo ligeiramente frio na Tancho.
        finCol = pigment == 2.0 ? vec3(0.735, 0.765, 0.805) : vec3(0.775, 0.775, 0.755);
        col *= 1.0 - (1.0 - hi) * 0.055 * sideShade;
        coat *= 0.86;
      } else if (pigment == 4.0) {
        col = mix(col, vec3(0.96, 0.80, 0.42), 0.12);
        finCol = mix(finCol, vec3(0.88, 0.74, 0.49), 0.24);
        sparkle *= 0.90;
        coat *= 0.90;
      } else {
        // Preservar os raios sem tornar o véu opaco.
        finCol = vec3(0.575, 0.635, 0.71);
        rough += 0.025;
      }
    }
