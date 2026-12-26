---
name: state-prediction-tk06-h02
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

### Skill: Valve Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A & B):**  
   - If **A < B** (LOW), **A decreases by 1**, **B remains unchanged**.  
     - *Evidence:* Trajectory H02, steps 1 and 3 (before [3,4,7,7] → after [2,4,7,7]).

2. **V3 (C & D):**  
   - If **C == D** (EQUAL), **no changes** to C or D.  
     - *Evidence:* Trajectory H02, step 5 (before [3,4,6,6] → after [4,4,6,6]).

**Unresolved Cases:**
- **V2 (B & C):** No consistent pattern observed due to conflicting data (e.g., step 4 in H02 shows B unchanged and C decreased by 1 when B < C, but A also changed, which violates valve assignment rules).  
- **V1 (A & B) when EQUAL:** Ambiguous (step 6 in H02 shows B decreases by 1 and C changes, but C is not affected by V1, suggesting data inconsistency).

**Untested Possibilities:**  
- Whether V1 (EQUAL) causes **B to decrease** or **A to increase**.  
- Whether V2 (HIGH or EQUAL) affects B and C in specific ways (e.g., B increases, C decreases).  

**Note:** Inconsistent data (e.g., step 4 and 6 in H02) may reflect typos or unmodeled interactions. Rules derived from consistent observations are prioritized.
