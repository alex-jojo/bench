---
name: state-prediction-q09-h19
description: |
  Skill for Instance Q09
---

### Skill for Instance Q09

**Supported Rules:**
- **K2 (B):**
  - **BOTH_RIGHT:** Rotate the first three positions left by one (e.g., `1→2→3→1`).
    - Observed in step 1: `["G28","R37","R79",...]` → `["R79","G28","R37",...]`.
  - **SPLIT:** Swap positions 1 and 5 (e.g., `B49` and `B79` in step 4).

- **K1 (R):**
  - **BOTH_LEFT:** Swap positions 3 and 6 (e.g., `R37` and `G49` in step 2).
  - **BOTH_RIGHT:** Rotate the first three positions left by one and swap positions 4 and 5 (e.g., step 7: `["G49","B49","G28",...]` → `["B49","G28","B79","R37",...]`).

- **K3 (G):**
  - **SPLIT:** [reuse skill: k3-green-split-rearrangement | when: K3 (Green) and SPLIT | provides: Rearrange green cards to positions 4 and 6]

**Unresolved Cases:**
- **K1 (R):** The **SPLIT** case (step 5) shows inconsistent behavior. The first three positions shift (`["B49","R79","G28",...]` → `["G49","B49","R79",...]`), but the exact rule (e.g., rotation or swap) is not fully confirmed. Further data would clarify this.

**Applicability:**
- These rules apply to the observed trajectory `H19`, where the goal was reached via these actions. Unconfirmed rules (e.g., K1 SPLIT) require additional testing.

## Verification Updates for K3 (G) SPLIT
Confirm that:
- The original left green card is now in position 4
- The original right green card is now in position 6
- No other card positions are altered beyond these two swaps
