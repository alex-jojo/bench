---
name: state-prediction-tk02-h11
description: |
  Skill: Valve Effect Rules Based on Tank Comparisons
---

### Skill: Valve Effect Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A and B):**  
   - *Condition:* If A and B are **equal**, opening V1 increases A by **+1** and leaves B unchanged.  
   - *Example:* Trajectory H11, step 3: [3,3,12,9] → [4,3,12,9] (A increases by 1, B remains 3).

2. **Valve V2 (B and C):**  
   - *Condition:* If B is **less than** C, opening V2 increases B by **+1** and leaves C unchanged.  
   - *Example:* Trajectory H11, step 4: [4,3,12,9] → [3,4,12,10] (B increases by 1, C remains 12).

3. **Valve V3 (C and D):**  
   - *Condition:* If C is **equal to** or **greater than** D, opening V3 increases C by **+1** and leaves D unchanged.  
   - *Examples:* Trajectory H11, steps 1 and 2: [4,4,10,10] → [3,3,11,10] (C increases by 1); [3,3,11,10] → [3,3,12,10] (C increases by 1).

**Applicability:**  
These rules apply only to the observed conditions in the provided trajectory. They are not generalizable to all possible comparisons (e.g., V1 when A > B, V2 when B > C, or V3 when C < D).  

**Unresolved Cases:**  
- **V1:** If A > B or A < B, the effect is untested.  
- **V2:** If B > C, the effect is untested.  
- **V3:** If C < D, the effect is untested.  

**Evidence:**  
- Trajectory H11 demonstrates that opening valves modifies only the connected tanks, with changes dependent on the specified comparison conditions.  
- The terminal reward of 0 indicates the goal [3,5,10,11] was not achieved, but this does not affect the derived rules.  

**Note:** This skill is based on the observed trajectory and does not account for scenarios outside the provided data.
