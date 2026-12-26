---
name: state-prediction-tk01-h19
description: |
  Skill: Valve Action Rules from Observed Trajectory H19
---

### Skill: Valve Action Rules from Observed Trajectory H19

**Established Rules:**
1. **V2 (B-C comparison):**
   - **EQUAL**: When B = C, opening V2 increases **C by +1** (observed in step 1: [8,7,7,7] → [8,7,8,7]).
   - **LOW**: When B < C, opening V2 decreases **B by -1**, increases **C by +1**, and decreases **D by -1** (observed in step 2: [8,7,8,7] → [8,6,9,6]).

2. **V3 (C-D comparison):**
   - **HIGH**: When C > D, opening V3 increases **A by +1** and **C by +1** (observed in steps 3, 6, and 7: e.g., [8,6,9,6] → [9,6,10,6]).

3. **V1 (A-B comparison):**
   - **HIGH**: When A > B, opening V1 increases **A by +1** and **C by +1** (observed in steps 5 and 7: e.g., [9,5,11,5] → [10,5,12,5]).

**Unresolved Cases:**
- **V2 (HIGH case)**: No observed instances where B > C during V2 operation.
- **V1 (EQUAL/LOW cases)**: No observed instances where A = B or A < B during V1 operation.
- **V3 (EQUAL/LOW cases)**: No observed instances where C = D or C < D during V3 operation.

**Applicability:**
- Rules are derived from **trajectory H19**, which shows consistent changes for the tested comparison cases.
- **Unconfirmed** behavior exists for untested cases (e.g., V2 HIGH, V1 EQUAL/LOW, V3 EQUAL/LOW). Alternative explanations (e.g., different delta vectors) remain possible without further evidence.
