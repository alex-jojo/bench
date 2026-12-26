---
name: state-prediction-q01-h10
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**

- **K1 (R):**
  - **BOTH_LEFT**: Pressing K1 swaps the two R cards when both are in positions 1–3 (observed in step 5 of H10: `[R49, R20, ...]` → `[R20, R49, ...]`).
  - **SPLIT**: Pressing K1 swaps the two R cards and moves them into the left half (observed in step 2 of H10: `[R20, ..., R49]` → `[R49, R20, ...]`).

- **K2 (B):**
  - **SPLIT**: Pressing K2 swaps the two B cards when one is in positions 1–3 and the other in 4–6 (observed in step 1 of H10: `[B75, ..., B32]` → `[B32, ..., B75]`).
  - **BOTH_RIGHT**: Pressing K2 moves the leftmost B in the right half (position 4) to the front (position 1) (observed in step 3 of H10: `[..., B32, ..., B75]` → `[B32, ..., B75]`).

- **K3 (G):**
  - **SPLIT** or **BOTH_RIGHT**: Pressing K3 swaps the two G cards (observed in steps 4 and 6 of H10: `[G23, ..., G75]` → `[G75, ..., G23]` and `[G75, G23]` → `[G23, G75]`).

**Unresolved Cases:**
- **K2 (BOTH_LEFT)**: No trajectory evidence exists for pressing K2 when both B cards are in the left half.
- **K1 (BOTH_RIGHT)**: No trajectory evidence exists for pressing K1 when both R cards are in the right half.

**Observations from H10:**
- K1 and K3 consistently swap cards under tested conditions.
- K2 behaves differently for SPLIT and BOTH_RIGHT cases, as documented.
