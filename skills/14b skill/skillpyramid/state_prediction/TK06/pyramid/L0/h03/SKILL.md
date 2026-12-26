---
name: state-prediction-tk06-h03
description: |
  Skill: Valve Action Effects from Trajectory H03
---

```markdown
### Skill: Valve Action Effects from Trajectory H03

**Supported Rules:**
1. **V1 (A-B):** When A is LOW compared to B (A < B), opening V1 decreases A by 1.  
   - Observed in steps 3 and 4 (before: [4,10,2,2] → [3,10,2,2], and [3,10,2,2] → [2,10,2,2]).

2. **V3 (C-D):**  
   - If C = D (EQUAL), opening V3 increases A by 1.  
     - Observed in steps 1, 2, and 5 (before: [2,10,2,2] → [3,10,2,2], etc.).  
   - If C > D (HIGH), opening V3 increases B by 1, decreases C by 1, and increases D by 1.  
     - Observed in step 7 (before: [3,10,3,1] → [3,11,2,2]).

3. **V2 (B-C):** When B > C (HIGH), opening V2 has no effect on all tanks.  
   - Observed in step 6 (before: [3,10,3,1] → [3,10,3,1]).

**Unresolved Cases:**  
- V1 in EQUAL (A = B) or HIGH (A > B) scenarios.  
- V2 in EQUAL (B = C) or LOW (B < C) scenarios.  
- V3 in LOW (C < D) scenarios.  

**Evidence:**  
- Trajectory H03 confirms the above rules for tested cases but does not rule out alternative behaviors for untested comparisons.  
- No contradictions in observed transitions.  
```
