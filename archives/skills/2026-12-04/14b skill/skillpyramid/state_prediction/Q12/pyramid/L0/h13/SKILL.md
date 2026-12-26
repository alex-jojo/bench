---
name: state-prediction-q12-h13
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Observed Rules:**

- **K2 (G):**
  - **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K2 swaps the first two cards (e.g., step 4: `[R60, B47, ...]` → `[R82, R60, ...]`). This was observed once; further testing is needed to confirm consistency.
  - **SPLIT**: When G cards are split (e.g., positions 1 and 4 in step 1), the action swaps B cards (B47 and B23) into positions 2–3. This is consistent with step 1 but untested in other split scenarios.

- **K3 (R):**
  - **SPLIT**: When R cards are split (e.g., positions 3 and 5 in step 2), the left R card moves to position 1, and the right R card moves to position 4 (e.g., `[R60, ..., R82]` → `[R60, ..., R82]` in step 2). This was observed once; other splits (e.g., step 3) show R82 moving to position 4, but the rule remains untested for consistency.
  - **BOTH_LEFT**: When both R cards are in positions 1–3 (e.g., step 5), pressing K3 swaps the first two R cards and moves the third card (B47) to position 1. This was observed once; further testing is required.

- **K1 (B):**
  - **BOTH_LEFT**: When both B cards are in positions 1–3 (e.g., step 7), pressing K1 swaps the third and fourth cards (e.g., `[B47, R82, R60, B23]` → `[B23, R60, R82, B47]`). This was observed once.
  - **SPLIT**: When B cards are split (e.g., positions 1 and 4 in step 8), the action swaps G cards (G75 and G54) with B cards (B23 and B47), moving G75 to position 1 and G54 to position 6. This was observed once.

**Unresolved Cases:**
- **K2 (G):** The effect of pressing K2 when G cards are in the right (BOTH_RIGHT) may vary (steps 4 vs. 6), but the same rule is expected per instance constraints.
- **K3 (R):** The SPLIT case may involve moving the left R card to position 1 and the right R card to position 4, but this requires further validation.

**Cited Trajectory IDs:**
- H13 (steps 1–8) confirms the above observations. The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps align with the inferred rules.
