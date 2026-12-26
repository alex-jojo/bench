---
name: state-prediction-q01-h04
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**
  - **BOTH_LEFT**: Swap the two red cards (e.g., step 2: R70 ↔ R86).
  - **SPLIT**: Move the red card in the right half to the front (e.g., step 4: R70 moved to front; step 5: R86 moved to front).
- **K2 (Blue):**
  - **BOTH_RIGHT**: Move the first blue card in the right half to the front (e.g., step 3: B97 moved to front).
  - **SPLIT**: Swap the split blue cards (e.g., step 7: B97 ↔ B30).
- **K3 (Green):**
  - **BOTH_LEFT**: Move the first green card in the left half to the end (e.g., step 1: G93 moved to end).
  - **SPLIT**: Move the green card in the right half to position 4 (e.g., step 8: G93 moved to position 4).

**Unresolved Cases:**
- K1 with both red cards in the right half (untested).
- K2 with both blue cards in the left half (untested).
- K3 with both green cards in the right half (untested).

**Trajectory Evidence:**
- **H04** confirms rules for K1 (BOTH_LEFT, SPLIT), K2 (BOTH_RIGHT, SPLIT), and K3 (BOTH_LEFT, SPLIT). No contradictions observed.
