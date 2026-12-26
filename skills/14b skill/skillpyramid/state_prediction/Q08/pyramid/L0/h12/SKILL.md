---
name: state-prediction-q08-h12
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**

- **K1 (inspects G):**
  - **SPLIT** (G cards in both halves): Rearrange using `[4,2,3,1,5,6]` (observed in step 1 of H12).
  - **BOTH_LEFT** (G cards in positions 1–3): Rearrange using `[1,2,4,5,6,3]` (observed in step 6 of H12).

- **K2 (inspects R):**
  - **SPLIT** (R cards split): Rearrange using `[1,3,4,5,6,2]` (observed in step 2 of H12).
  - **BOTH_LEFT** (R cards in positions 1–3): Rearrange using `[4,1,2,3,5,6]` (observed in step 3 of H12).
  - **BOTH_RIGHT** (R cards in positions 4–6): Rearrange using `[1,2,5,4,3,6]` (observed in step 5 of H12).

- **K3 (inspects B):**
  - **BOTH_LEFT** (B cards in positions 1–3): Rearrange using `[1,6,3,4,5,2]` (observed in step 4 of H12).

**Applicability:**
- Use the above rules based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the positions of the inspected color (G for K1, R for K2, B for K3) before pressing the key.

**Unresolved Cases:**
- **K3** lacks data for **SPLIT** or **BOTH_RIGHT** branches.
- **K1** has no observed case for **BOTH_RIGHT** (G cards in positions 4–6).

**Evidence:**
- Confirmed via trajectory H12 (steps 1–6), which achieved the goal with reward 1. Each key press aligns with the derived rules. Failed episodes (if any) would provide additional constraints, but this trajectory fully validates the observed cases.
