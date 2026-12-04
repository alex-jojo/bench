---
name: state-prediction-q02-h07
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Observed Rules for Key Actions:**

- **K1 (B):**
  - **SPLIT**: When both B cards are split (one in left half, one in right), move the right card to position 1 and the left card to position 2. *(Observed in step 1 of H07: B56 (pos 4) → 1, B72 (pos 1) → 2)*
  - **BOTH_LEFT**: When both B cards are in the left half, move the left card (position 2) to position 5. *(Observed in step 3 of H07: B56 (pos 2) → 5)*

- **K2 (G):**
  - **BOTH_RIGHT**: When both G cards are in the right half, swap them so the right card moves to position 1 and the left card moves to position 5. *(Observed in step 2 of H07: G71 (pos 5) → 1, G89 (pos 4) → 5)*
  - **BOTH_LEFT**: When both G cards are in the left half, move the right card (position 2) to position 6. *(Observed in step 4 of H07: G89 (pos 2) → 6)*
  - **SPLIT**: When both G cards are split (one in left, one in right), move the right card (position 6) to position 3. *(Observed in step 5 of H07: G89 (pos 6) → 3)*

**Applicability & Unresolved Cases:**
- These rules are derived from the single successful trajectory (H07). They may not generalize to all cases, as only one example is provided.
- **Untested possibilities** include:
  - K1 on **BOTH_RIGHT** or **SPLIT** (other than step 1).
  - K2 on **BOTH_LEFT** (other than step 4).
  - K3 (R) is not tested in this trajectory.
- **Confirmed cases** are those explicitly observed in H07. No contradictions are noted in this instance.
