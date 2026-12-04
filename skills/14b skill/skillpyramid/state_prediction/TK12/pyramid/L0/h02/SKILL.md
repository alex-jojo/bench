---
name: state-prediction-tk12-h02
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules:**
1. **V1 (A-B):** When A ≥ B (EQUAL/HIGH), opening V1 decreases A by 1 and leaves B unchanged.  
   - *Evidence:* Trajectory H02, Steps 1 and 4 (`[7,7,6,9]` → `[6,7,6,9]`, `[8,7,6,7]` → `[7,7,6,7]`).

2. **V2 (B-C):** When B > C (HIGH), opening V2 decreases B by 1 and leaves C unchanged.  
   - *Evidence:* Trajectory H02, Steps 3 and 5 (`[7,8,5,9]` → `[8,7,5,8]`, `[7,7,6,7]` → `[8,6,6,6]`).

3. **V3 (C-D):** When C = D (EQUAL), opening V3 increases C by 1 and leaves D unchanged.  
   - *Evidence:* Trajectory H02, Step 6 (`[8,6,6,6]` → `[8,6,7,6]`).

**Unresolved Cases:**
- No data on V1 behavior when A < B (LOW).  
- No data on V2 behavior when B ≤ C (EQUAL/LOW).  
- No data on V3 behavior when C < D (LOW) or C > D (HIGH).  

**Note:** Inconsistencies in tank changes for non-assigned tanks (e.g., A/B in V3 steps) suggest potential data errors, but rules are derived strictly from observed valve-tank interactions.
