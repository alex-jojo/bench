---
name: state-prediction-tk11-h01
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H01:**

1. **V1 (A-B):**
   - **EQUAL (A = B):** A decreases by 1, B increases by 1 (e.g., step 1: [6,6,4,3] → [5,7,4,3]).
   - **LOW (A < B):** A increases by 1, B decreases by 1 (e.g., step 3: [5,7,4,2] → [6,6,4,3]).
   - **HIGH (A > B):** Unconfirmed. Only one example shows B increasing by 1 without A changing (step 5: [6,5,3,3] → [6,6,3,3]), but this may not generalize.

2. **V2 (B-C):**
   - **HIGH (B > C):** C decreases by 1 (e.g., step 2: [5,7,4,3] → [5,7,4,2]).
   - **LOW (B < C):** Not tested in this trajectory.

3. **V3 (C-D):**
   - **HIGH (C > D):** C decreases by 1 (e.g., step 4: [6,6,4,3] → [6,5,3,3]), but D remains unchanged (possibly an error or untested behavior).

**Unresolved Cases:**
- V1’s effect when A > B is unconfirmed (only one example).
- V2’s effect when B < C is untested.
- V3’s effect on D when C > D is unclear (D unchanged in step 4, which may be an error or a rule not yet observed).

**Applicability:**
- The rules for V1 (EQUAL and LOW) and V2 (HIGH) are supported by trajectory H01. Other scenarios remain untested and require further validation.
