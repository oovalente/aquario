      // Aquário · ouro contínuo. O relevo e a luz acompanham cada escama.
      float flank = smoothstep(0.28, 1.0, abs(yn));
      vec3 gold = mix(vec3(1.0, 0.75, 0.13), vec3(0.92, 0.57, 0.075), flank);
      float border = clamp(rim * 0.78 + scaleOcc * 0.48, 0.0, 1.0);
      col = mix(gold, vec3(0.67, 0.34, 0.055), border);
      col *= 1.0 + 0.12 * (sh2.x - 0.5) * aa + 0.06 * (n - 0.5);
      metal = 0.48;
      rough = mix(0.32, 0.41, border);
      sparkle = 0.73;
      coat = 0.78;
