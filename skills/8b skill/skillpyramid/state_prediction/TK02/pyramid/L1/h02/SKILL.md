---
name: state-prediction-tk02-h02
description: |
  Skill: Valve Delta Rules for Comparison Cases with reused LOW delta vectors
---

### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules**  
- **V1 (A vs B):**  
  - **LOW (A < B):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: [1,0,0,0]]  
- **V2 (B vs C):**  
  - **LOW (B < C):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: [-1,+1,0,+1]]  
  - **EQUAL (B == C):** Delta = `[0, 0, +1, -1]` (step 1: C increased, D decreased).  
  - **HIGH (B > C):** Delta = `[-1, 0, 0, 0]` (step 4: A decreased).  
- **V3 (C vs D):**  
  - **LOW (C < D):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: [-1,0,-1,0]]  

**Unresolved Cases**  
- **V1 EQUAL/HIGH (A == B or A > B):** No evidence from trajectory H02.  
- **V2 EQUAL/HIGH (B == C or B > C):** Only EQUAL is confirmed; HIGH is inferred but not tested.  
- **V3 EQUAL/HIGH (C == D or C > D):** Only LOW is confirmed; others are untested.  

**Observations**  
- Trajectory **H02** demonstrates consistent delta patterns for the tested cases.  
- All changes are applied simultaneously, and negative values are clamped to 0 (e.g., step 3: C decreased to 8).  
- The final state matches the goal `[2,9,7,10]`, validating the rules' applicability.  

**Note:** Untested scenarios (e.g., V1 HIGH) may behave differently but are not ruled out by this evidence.
