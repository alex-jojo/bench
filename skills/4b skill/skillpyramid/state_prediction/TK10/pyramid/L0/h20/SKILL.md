---
name: state-prediction-tk10-h20
description: |
  Skill: Valve Delta Rules from Trajectory H20
---

```markdown
### Skill: Valve Delta Rules from Trajectory H20

**Supported Rules:**
1. **V2 (B & C) - EQUAL (B=C):** Delta vector [0, -1, +1, 0].  
   - Applied in step 1: Before [10,2,2,2] → After [10,1,2,3].  
   - Contradicts D change, but trajectory shows D increases by 1.  

2. **V1 (A & B) - HIGH (A>B):** Delta vector [1, 0, -1, +1].  
   - Applied in step 2: Before [10,1,2,3] → After [11,1,1,4].  
   - C and D change, which conflicts with valve assignment (only A & B should change).  

3. **V3 (C & D) - LOW (C<D):** Delta vector [0, 0, 0, -1].  
   - Applied in step 4: Before [12,1,0,5] → After [12,1,0,4].  

**Unresolved Cases:**
- **V1 in HIGH case:** Delta vector [1, 0, 0, 0] (only A changes) is inconsistent with step 2's D increase.  
- **V2 in EQUAL case:** Delta vector [0, -1, 0, +1] (D changes) contradicts valve assignment to B & C.  

**Evidence:**
- Trajectory H20 shows inconsistent delta vectors for V1 and V2, suggesting possible errors in the problem setup or misinterpretation of valve assignments.  
- The rules derived from the steps are not strictly aligned with the valve assignments, but they are the only way to reconcile the observed after states.  

**Conclusion:**
The recorded trajectory provides partial evidence for specific delta vectors, but inconsistencies suggest unresolved cases. Further data or clarification is needed to confirm the correct rules for valve actions.
```
