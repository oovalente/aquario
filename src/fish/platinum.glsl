      // Platina fria com bordas de escama cinza-azuladas e reflexos claros.
      vec3 pearl = mix(vec3(0.97, 0.98, 1.0), vec3(0.69, 0.74, 0.82),
                       smoothstep(0.24, 1.0, abs(yn)));
      col = pearl * (1.0 + 0.08 * (sh2.x - 0.5) * aa - 0.18 * rim - 0.09 * scaleOcc);
      metal = 0.43;
      rough = 0.34 + 0.06 * rim;
      sparkle = 0.58;
      coat = 0.76;
