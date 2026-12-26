---
name: state-prediction-q02-h02
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**

- **K1 (B):**
  - **BOTH_LEFT**: Swap positions 2 and 5 (e.g., H02 step2: B89 at pos2 → pos5, R26 at pos5 → pos2).
  - **SPLIT**: Swap positions 3 and 4 (e.g., H02 step3: B24 at pos3 → pos4, R43 at pos4 → pos1; note: this step also involves a rotation of the first three positions, but the key swap is between pos3 and pos4).
  - **BOTH_RIGHT**: Swap positions 3 and 6 (e.g., H02 step5: G50 at pos3 → pos6, R26 at pos6 → pos5).

- **K2 (G):**
  - **BOTH_LEFT**: Swap positions 2 and 6 (e.g., H02 step1: G50 at pos2 → pos6, R26 at pos5 → pos2).
  - **SPLIT**: Swap positions 3 and 6 (e.g., H02 step4: G50 at pos6 → pos3, R26 at pos3 → pos6).

- **K3 (R):**
  - **SPLIT**: Swap positions 4 and 5 (e.g., H02 step6: R26 at pos5 → pos4, B89 at pos4 → pos5).

**Applicability:**
- These rules apply when the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) is determined by the positions of the two inspected cards (B, G, or R) in the queue.
- The rules are consistent with all transitions in trajectory H02, which successfully reached the goal.

**Unresolved Cases:**
- **K1 (B) SPLIT**: The observed step (H02 step3) involves a rotation of the first three positions in addition to the pos3 ↔ pos4 swap. This may indicate a more complex rule or a secondary effect not fully captured by the current observations. Further evidence is needed to confirm or refine this behavior.

**Citations:**
- H02 step2: K1 (BOTH_LEFT) swaps pos2 ↔ pos5.
- H02 step3: K1 (SPLIT) swaps pos3 ↔ pos4 (with additional rotation).
- H02 step5: K1 (BOTH_RIGHT) swaps pos3 ↔ pos6.
- H02 step1: K2 (BOTH_LEFT) swaps pos2 ↔ pos6.
- H02 step4: K2 (SPLIT) swaps pos3 ↔ pos6.
- H02 step6: K3 (SPLIT) swaps pos4 ↔ pos5.
