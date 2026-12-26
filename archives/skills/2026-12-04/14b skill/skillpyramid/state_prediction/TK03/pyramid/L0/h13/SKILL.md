---
name: state-prediction-tk03-h13
description: |
  Provisional Skill
---

### Provisional Skill

**Observed Rules from Trajectory H13:**

1. **V1 (A-B):**
   - **EQUAL (A == B):** A increases by 1, B decreases by 1 (step 4: [4,4] → [5,3]).
   - **HIGH (A > B):** A increases by 1, B remains unchanged (step 6: [4,2] → [5,2]).
   - **LOW (A < B):** Untested.

2. **V2 (B-C):**
   - **LOW (B < C):** B decreases by 1, C increases by 1 (step 5: [3,5] → [2,6]).
   - **EQUAL (B == C):** Untested.
   - **HIGH (B > C):** Untested.

3. **V3 (C-D):**
   - **EQUAL (C == D):** C decreases by 1, D remains unchanged (steps 1 and 3: [7,7] → [6,7]; [7,7] → [6,7]).
   - **LOW (C < D):** C increases by 1, D remains unchanged (step 2: [6,7] → [7,7]).
   - **HIGH (C > D):** Untested.

**Unresolved Cases:**
- V1's effect when A < B.
- V2's effects when B == C or B > C.
- V3's effect when C > D.

**Evidence Rules Out:**
- No observed contradictions to the above rules in H13. All tested cases align with the described changes.

**Trajectory Cited:** H13 (steps 1–6).
