---
name: state-prediction-q08-h04
description: |
  Provisional Skill for Instance Q08
---

### Provisional Skill for Instance Q08

**Key Rules Identified:**

- **K1 (G):**
  - **BOTH_LEFT**: When both G cards are in positions 1–3, **swap positions 3 and 6** (observed in step 2, trajectory H04).
  - **BOTH_RIGHT**: When both G cards are in positions 4–6, **swap positions 1 and 5** (observed in step 4, trajectory H04).
  - **SPLIT**: When G cards are split (one in 1–3, one in 4–6), **swap positions 1 and 4** (observed in step 5, trajectory H04).

- **K2 (R):**
  - **BOTH_RIGHT**: When both R cards are in positions 4–6, **swap positions 3 and 5** (observed in step 1, trajectory H04).
  - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), **swap positions 2 and 6, and positions 4 and 5** (observed in step 3, trajectory H04).

**Unresolved Cases:**
- No evidence yet for **K3 (B)** or cases where the color cards are in **SPLIT** configurations for **K1** or **K2** beyond the observed steps. A single example does not confirm universal rules.

**Cited Trajectory:**
- **H04** demonstrates these rules across steps 1–5, achieving the goal with reward 1. Intermediate steps validate the branching logic for K1 and K2.
