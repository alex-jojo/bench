---
name: state-prediction-q08-h15
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**

- **K1 (G):**
  - **SPLIT**: Swap positions 1 and 4 (e.g., Trajectory H15, Step 3: G cards at positions 2 and 5 → swapped positions 1 and 4).
  - **BOTH_RIGHT**: Swap positions 1 and 5 (e.g., Trajectory H15, Step 5: G cards at positions 4 and 6 → swapped positions 1 and 5).

- **K3 (B):**
  - **SPLIT**: Swap positions 1 and 6 (e.g., Trajectory H15, Step 6: B cards at positions 3 and 4 → swapped positions 1 and 6).
  - **BOTH_RIGHT**: Rotate the first three positions (1→2→3→1) (e.g., Trajectory H15, Step 7: B cards at positions 4 and 5 → rotated first three positions).

**Unresolved Cases:**
- **K2 (R)**: The SPLIT case shows inconsistent behavior. In Step 1 (R cards at positions 3 and 5), positions 2 and 4 were swapped, but in Step 4 (R cards at positions 1 and 6), positions 2 and 6 and 4 and 5 were swapped. This inconsistency suggests the rule for K2, SPLIT is not yet determined and requires further observation.

**Observations:**
- All supported rules are derived from direct transitions in the provided trajectory (H15). Conflicts in K2, SPLIT indicate the need for additional data to resolve the rule.
