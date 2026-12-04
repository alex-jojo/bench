## Transition rules

For each key press, first determine the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the key's assigned color cards. Apply the following deterministic rules:

- **K1 (G):**
  - BOTH_LEFT: Swap positions 1 and 6.
  - SPLIT: Leave cards unchanged.
  - BOTH_RIGHT: Swap positions 2 and 4.

- **K2 (B):**
  - BOTH_LEFT: Swap positions 1 and 4.
  - SPLIT: Move left B to position 3, right B to position 6.
  - BOTH_RIGHT: Swap positions 2 and 5.

- **K3 (R):**
  - BOTH_LEFT: Swap positions 3 and 5.
  - SPLIT: Swap positions 2 and 6.
  - BOTH_RIGHT: Swap positions 2 and 4.

**Guardrails:**
1. Before pressing a key, explicitly verify the positions of both target color cards (using inspection_colors) to determine their configuration.
2. Only apply the rule corresponding to the confirmed configuration for that key; do not assume cross-color interactions or untested scenarios.
3. If a configuration is unobserved for a key, avoid applying rules derived from partial observations.