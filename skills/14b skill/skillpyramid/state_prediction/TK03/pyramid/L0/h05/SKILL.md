---
name: state-prediction-tk03-h05
description: |
  Skill: Valve Action Rules from Trajectory H05
---

### Skill: Valve Action Rules from Trajectory H05

**Observed Rules:**
1. **V1 (A-B)**: When **A > B** (HIGH), the delta is `[+1, 0, 0, 0]` (A increases by 1, others unchanged).  
   - *Evidence*: Step 1 of H05: `[8,5,10,3]` → `[9,5,10,3]`.

2. **V2 (B-C)**: When **B < C** (LOW), the delta is `[-1, -1, +1, 0]` (A and B decrease by 1, C increases by 1).  
   - *Evidence*: Step 2 of H05: `[9,5,10,3]` → `[8,4,11,3]`.

3. **V3 (C-D)**: When **C > D** (HIGH), the delta is `[0, 0, -1, 0]` (C decreases by 1, others unchanged).  
   - *Evidence*: Steps 3 and 4 of H05: `[8,4,11,3]` → `[8,4,10,3]` → `[8,4,9,3]`.

**Unresolved Cases:**
- Rules for **V1** when A < B (LOW) or A = B (EQUAL) are untested.
- Rules for **V2** when B = C (EQUAL) or B > C (HIGH) are untested.
- Rules for **V3** when C < D (LOW) or C = D (EQUAL) are untested.

**Conclusion:**  
The trajectory confirms specific valve behaviors for observed comparison cases but does not rule out alternative effects for untested scenarios. Apply the above deltas only when the observed comparison cases match.
