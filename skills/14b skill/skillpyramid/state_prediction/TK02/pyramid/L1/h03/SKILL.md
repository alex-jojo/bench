---
name: state-prediction-tk02-h03
description: |
  Skill: Valve Action Delta Rules from Observed Trajectory (with shared delta application)
---

### Skill: Valve Action Delta Rules from Observed Trajectory

**Supported Rules:**
1. **V1 (A-B):**  
   - If **A < B (LOW)**, apply `[+1, 0, 0, 0]` (observed in step 3: `before [6,7,7,11]` → `after [7,7,7,11]`).  
2. **V2 (B-C):**  
   - If **B < C (LOW)**, apply `[-1, +1, 0, +1]` (observed in steps 1–2: `before [8,5,7,9]` → `after [7,6,7,10]`).  
   - If **B > C (HIGH)**, apply `[-1, 0, 0, 0]` (observed in step 5: `before [5,7,5,11]` → `after [4,7,5,11]`).  
3. **V3 (C-D):**  
   - If **C < D (LOW)**, apply `[-1, 0, -1, 0]` (observed in steps 4–5–7: `before [7,7,7,11]` → `after [6,7,6,11]`).  

**Applicability:**  
These rules are derived from the trajectory `H03` and apply to the observed comparison cases. All changes are applied simultaneously, with levels clamped at zero if negative.  

**Unresolved Cases:**  
- **V1 (A-B):** No data for **EQUAL** or **HIGH** cases (e.g., A = B or A > B).  
- **V2 (B-C):** No data for **EQUAL** (B = C).  
- **V3 (C-D):** No data for **EQUAL** or **HIGH** (C = D or C > D).  

**Evidence:**  
- Trajectory `H03` confirms the above deltas for tested cases.  
- Unobserved cases remain untested and cannot be ruled out.  

**Workflow:**
1. Identify the specified valve (V1, V2, or V3) and its connected tank pair.
2. Compare the connected tanks to determine the comparison case (HIGH, EQUAL, or LOW).
3. Select the predefined delta vector for the valve and comparison case.
4. [reuse skill: valve-delta-application | when: applying valve-specific deltas | provides: tank level updates based on comparison state]
