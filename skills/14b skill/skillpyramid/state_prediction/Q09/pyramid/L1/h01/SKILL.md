---
name: state-prediction-q09-h01
description: |
  Provisional Skill for Instance Q09 with atomic swap delegation
---

### Provisional Skill for Instance Q09

**Supported Rules:**
- **K1 (R):** When the inspection key K1 is pressed, trigger card repositioning across halves via [reuse skill: swap-cards-across-halves-based-on-color-position | when: inspection color R | provides: cross-half card swaps for red].  
  *(Observed in H01 step 1: R61 (pos 4) → pos 1, R27 (pos 2) → pos 3, G99 (pos 1) → pos 2.)*

- **K2 (B):** When the inspection key K2 is pressed, trigger card repositioning across halves via [reuse skill: swap-cards-across-halves-based-on-color-position | when: inspection color B | provides: cross-half card swaps for blue].  
  *(Observed in H01 step 2: R61 (pos 1) ↔ R27 (pos 3).)*

- **K3 (G):**  
  - When the inspection key K3 is pressed, trigger card repositioning across halves via [reuse skill: swap-cards-across-halves-based-on-color-position | when: inspection color G | provides: cross-half card swaps for green].  
    *(Observed in H01 steps 3–4: G99 (pos 3) → pos 6, G39 (pos 5) → pos 4; G39 (pos 4) ↔ R61 (pos 2).)*

**Applicability:**  
These rules apply to the observed cases in trajectory H01. Untested possibilities (e.g., K1 with both reds in the same half, K2 with both blues in the same half, K3 with both greens in the left half) remain unresolved. The evidence does not rule out alternative explanations for unobserved cases.

**Unresolved Cases:**  
- K1 with both reds in the same half.  
- K2 with both blues in the same half.  
- K3 with both greens in the left half.  

**Trajectory Reference:**  
- H01 steps 1–4 confirm the rules for K1 (split), K2 (split), and K3 (split → both right → swap 2/4).
