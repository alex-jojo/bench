---
name: state-prediction-q09-h18
description: |
  Skill: Key Press Rearrangement Rules (Instance Q09) with shared swap operation
---

### Skill: Key Press Rearrangement Rules (Instance Q09)

**Observed Rules:**
1. **K1 (R):**
   - **BOTH_LEFT** (R cards in positions 1–3): [reuse skill: swap-cards-across-halves-based-on-color-position | when: R cards in BOTH_LEFT | provides: swap rightmost R with position 6]
   - **SPLIT** (R cards in positions 3 and 5): [reuse skill: swap-cards-across-halves-based-on-color-position | when: R cards in SPLIT | provides: swap position 3 with 1 and position 5 with 4]

2. **K3 (G):**
   - **BOTH_RIGHT** (G cards in positions 4–6): [reuse skill: swap-cards-across-halves-based-on-color-position | when: G cards in BOTH_RIGHT | provides: swap position 4 with 2]

3. **K2 (B):**
   - **BOTH_LEFT** (B cards in positions 1–3): [reuse skill: swap-cards-across-halves-based-on-color-position | when: B cards in BOTH_LEFT | provides: swap position 3 with 4]

**Applicability:**
- These rules apply to the configurations observed in trajectory **H18**, which successfully reached the goal. For example, the final K1 press in **H18** used the **SPLIT** rule to complete the target queue.

**Unresolved Cases:**
- No evidence is provided for **K1** in **BOTH_RIGHT** or **SPLIT** scenarios beyond the final step, or for **K2** and **K3** in **SPLIT** or **BOTH_LEFT** cases. Alternative explanations (e.g., different swap targets) remain possible without additional data.

**Trajectory Evidence:**
- **H18** confirms the rules for **K1 (BOTH_LEFT/SPLIT)**, **K3 (BOTH_RIGHT)**, and **K2 (BOTH_LEFT)**.
