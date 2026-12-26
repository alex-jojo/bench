---
name: state-prediction-q06-h01
description: |
  Skill: Key Press Rearrangement Rules for Q06
---

### Skill: Key Press Rearrangement Rules for Q06

**Supported Rules:**
- **K1 (inspects G):**
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, apply the rearrangement `[3,1,2,4,5,6]` (observed in step 2 of H01).
  - **SPLIT**: When green cards are split between halves, apply `[1,2,3,6,5,4]` (observed in step 4 of H01).

- **K2 (inspects B):**
  - **SPLIT**: When blue cards are split between halves, apply `[2,3,4,5,6,1]` (observed in step 1 of H01).
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, apply `[4,1,2,3,5,6]` (observed in step 3 of H01).

**Applicability:**
- Use the above rules based on the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the positions of the inspected color before each key press.

**Unresolved Cases:**
- **K1 (BOTH_LEFT)**: No observation in H01 tests this branch (green cards both in positions 1–3). Cannot confirm or rule out a rule.
- **K2 (BOTH_RIGHT)**: No observation in H01 tests this branch (blue cards both in positions 4–6). Cannot confirm or rule out a rule.

**Evidence:**
- Rules derived from H01 steps 1–4. Terminal reward confirms the goal was reached using these actions.
