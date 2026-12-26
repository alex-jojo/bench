---
name: state-prediction-tk04-h03
description: |
  Skill: Valve Action Effects from Trajectory H03
---

```markdown
### Skill: Valve Action Effects from Trajectory H03

**Observed Rules:**
1. **V1 (A-B comparison) when HIGH (A > B):**  
   - `delta = [1, 0, -1, 1]`  
   - **Applies to:** A increases by 1, B unchanged, C decreases by 1, D increases by 1.  
   - **Evidence:** Steps 1, 3, 6 of H03.

2. **V3 (C-D comparison) when LOW (C < D):**  
   - `delta = [1, 0, 1, -1]`  
   - **Applies to:** A increases by 1, B unchanged, C increases by 1, D decreases by 1.  
   - **Evidence:** Steps 2, 4, 5 of H03.

3. **V2 (B-C comparison) when HIGH (B > C):**  
   - `delta = [1, -1, 1, 0]`  
   - **Applies to:** A increases by 1, B decreases by 1, C increases by 1, D unchanged.  
   - **Evidence:** Step 7 of H03.

**Unresolved Cases:**  
- No observations for V1 (EQUAL, LOW), V2 (EQUAL, LOW), or V3 (EQUAL, HIGH).  
- **Untested possibilities:** These cases could have different delta rules, but the evidence does not rule them out.  

**Applicability:**  
- The rules above are supported by the trajectory H03.  
- Other scenarios require further testing to confirm or refute these patterns.
```
