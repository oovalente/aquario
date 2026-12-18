    // Reflexo prateado no flanco dos pequenos e luz de recorte nos Blue Tangs.
    if (!koi) {
      if (id < 1.5) {
        lit += vec3(0.44, 0.58, 0.56) * (0.16 + 0.84 * facing) * (1.0 - 0.65 * flank);
      } else {
        lit += vec3(0.035, 0.085, 0.14) * facing * flank;
      }
    }
