---
name: state-prediction-tk05-h04
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H04:**

1. **V1 (A-B):**
   - **EQUAL (A = B):** A decreases by 1 (e.g., Step 5: [7,7,9,0] → [6,7,9,0]).
   - **LOW (A < B):** A decreases by 1, C increases by 1 (e.g., Step 6: [6,7,9,0] → [5,7,10,0]).

2. **V2 (B-C):**
   - **HIGH (B > C):** C increases by 1 (e.g., Step 2: [8,8,7,2] → [8,8,8,2]).
   - **EQUAL (B = C):** A decreases by 1, C increases by 1, D decreases by 1 (e.g., Step 3: [8,8,8,2] → [7,8,9,1]).

3. **V3 (C-D):**
   - **HIGH (C > D):** B decreases by 1, D decreases by 1 (clamped to 0 if negative) (e.g., Steps 1, 4, 7, 8).

**Untested Possibilities:**
- V1 when A > B (no observed steps).
- V2 when B < C (no observed steps).
- V3 when C = D or C < D (no observed steps).

**Evidence Summary:**
- The observed rules are confirmed by steps in H04 (e.g., Step 5 for V1-EQUAL, Step 3 for V2-EQUAL).
- Other cases (e.g., V1-HIGH, V2-LOW, V3-EQUAL/LOW) remain untested and cannot be ruled out.
