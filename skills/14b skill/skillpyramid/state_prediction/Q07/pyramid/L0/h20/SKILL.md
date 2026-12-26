---
name: state-prediction-q07-h20
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Observed Rules from Trajectory H20:**

- **K3 (G):**
  - **BOTH_RIGHT**: When both G cards are in positions 4–6, the fourth card moves to the end (observed in step 1: `["B62","R25","B67","R10","G62","G66"]` → `["B62","R25","B67","G62","G66","R10"]`).
  - **SPLIT**: When G cards are split (one in 1–3, one in 4–6), swap the third and sixth cards (observed in step 3: `["G62","B62","R25","B67","G66","R10"]` → `["G62","B62","R10","B67","G66","R25"]`).
  - **BOTH_LEFT**: When both G cards are in positions 1–3, move the first card to the end (observed in step 5: `["G66","G62","B62","R10","B67","R25"]` → `["G62","B62","R10","B67","R25","G66"]`).

- **K1 (B):**
  - **BOTH_LEFT**: When both B cards are in positions 1–3, move the fourth card to the front, followed by positions 1–3 (observed in step 2: `["B62","R25","B67","G62","G66","R10"]` → `["G62","B62","R25","B67","G66","R10"]`).

- **K2 (R):**
  - **SPLIT**: When R cards are split (one in 1–3, one in 4–6), move the fifth card to the front, followed by positions 1–4 and the sixth card (observed in step 4: `["G62","B62","R10","B67","G66","R25"]` → `["G66","G62","B62","R10","B67","R25"]`).

**Applicability & Unresolved Cases:**
- These rules apply to the specific branches observed in H20. Each rule is derived from a single example and may not generalize without further testing.
- **Unresolved**: No evidence exists for K1 (BOTH_RIGHT/SPLIT) or K2 (BOTH_LEFT/BOTH_RIGHT) in this trajectory. Their rules remain untested.
