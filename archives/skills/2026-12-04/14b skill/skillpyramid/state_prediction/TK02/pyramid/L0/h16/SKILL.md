---
name: state-prediction-tk02-h16
description: |
  Skill: Valve-Induced Level Adjustments Based on Comparison States
---

### Skill: Valve-Induced Level Adjustments Based on Comparison States

**Observed Rules:**
1. **V1 (A-B)**: When **A is LOW** compared to B, opening V1 increases **A by +1** and leaves others unchanged.  
   - *Evidence*: Step 2 (before [1,8,6,11] → after [2,8,6,11]).  

2. **V3 (C-D)**: When **C is LOW** compared to D, opening V3 decreases **A and C by -1** and leaves others unchanged.  
   - *Evidence*: Steps 1 and 3 (before [2,8,7,11] → [1,8,6,11], and before [2,8,6,11] → [1,8,5,11]).  

3. **V2 (B-C)**: When **B is HIGH** compared to C, opening V2 decreases **A by -1** and leaves others unchanged.  
   - *Evidence*: Step 4 (before [1,8,5,11] → after [0,8,5,11]).  

**Unresolved Cases:**  
- No evidence for **EQUAL** or **HIGH** comparisons for V1, V2, or V3.  
- No data on how valves behave when their connected tanks are EQUAL.  

**Applicability:**  
These rules apply to the observed comparison states in trajectory **H16**. Other scenarios (e.g., V1 when A is HIGH/EQUAL, V3 when C is HIGH/EQUAL) remain untested and require further observation.  

**Note:** The goal [0,8,6,11] was not reached (final state: [0,8,5,11]), but this does not invalidate the observed rules.
