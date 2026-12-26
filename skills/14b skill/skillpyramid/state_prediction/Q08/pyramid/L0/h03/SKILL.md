---
name: state-prediction-q08-h03
description: |
  Skill: Key Press Rearrangement Rules for Q08
---

### Skill: Key Press Rearrangement Rules for Q08

**Supported Rules:**
1. **K1 (G):**
   - **BOTH_RIGHT:** When both G cards are in positions 4–6, the G cards are swapped to positions 1 and 5 (e.g., H03 Step 1: G60→1, G7→5).
   - **BOTH_LEFT:** No observable change (e.g., H03 Step 7: G cards in positions 1–2, K1 press leaves queue unchanged).
   - **SPLIT:** No change (e.g., H03 Step 4: G cards in positions 2 and 6, K1 press leaves them unchanged).

2. **K3 (B):**
   - **SPLIT:** Move the right B to position 1 and the left B to position 3 (e.g., H03 Step 2: B90→1, B56→3).
   - **BOTH_LEFT:** Swap G cards at positions 2 and 6 (e.g., H03 Step 3: G60→6, G7→2).
   - **BOTH_RIGHT:** Swap G cards at positions 2 and 6 (e.g., H03 Step 5: G7→1, G60→2).

3. **K2 (R):**
   - **BOTH_RIGHT:** Swap R cards at positions 5 and 3 (e.g., H03 Step 8: R11→3, R44→6).

**Unresolved Cases:**
- K3's **BOTH_RIGHT** behavior is not tested in this trajectory.
- K2's **SPLIT** and **BOTH_LEFT** behaviors are untested.
- No evidence for K1's **SPLIT** behavior beyond inaction.

**Observations from H03:**
- K1 affects G cards only in **BOTH_RIGHT** cases.
- K3 alters B positions in **SPLIT** and **BOTH_LEFT** cases, indirectly affecting G cards.
- K2 swaps R cards in **BOTH_RIGHT** but requires further testing for other branches.
