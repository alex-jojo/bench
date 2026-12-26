---
name: state-prediction-tk03-h14
description: |
  Skill: Valve Effect Inference from Trajectory Observations with Reuse
---

### Skill: Valve Effect Inference from Trajectory Observations

**Supported Rules:**
1. **V3 (C & D):**  
   [reuse skill: valve-comparison-adjustment | when: V3 EQUAL | provides: adjust C and D]  
   *Example:* Step 2: [2,9,3,3] → [1,9,2,3] (A: -1, C: -1).

2. **V2 (B & C):**  
   [reuse skill: valve-comparison-adjustment | when: V2 LOW | provides: adjust B and C]  
   *Example:* Step 5: [0,10,1,2] → [0,11,2,2] (C: +1).

3. **V1 (A & B):**  
   [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: adjust A and B]  
   *Example:* Step 3: [1,9,2,3] → [1,10,2,2] (B: +1, D: -1).

**Unresolved Cases:**  
- **V2 (EQUAL/LOW):** No observed data for B = C or B < C.  
- **V3 (HIGH):** No observed data for C > D.  
- **V1 (EQUAL/LOW):** No observed data for A = B or A > B.

**Applicability:**  
These rules apply only to the recorded comparison cases in the trajectory. Other scenarios remain untested and could vary. The evidence rules out specific outcomes (e.g., V3 in EQUAL case does not cause D to change), but alternative explanations exist for unresolved cases.
