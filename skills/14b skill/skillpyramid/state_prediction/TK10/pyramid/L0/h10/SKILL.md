---
name: state-prediction-tk10-h10
description: |
  Skill: Valve Action Patterns from Trajectory H10
---

```markdown
### Skill: Valve Action Patterns from Trajectory H10

**Observed Rules:**
1. **V3 (C-D) EQUAL → [A+1, B+1, C0, D-1]**  
   - Confirmed in step 1: C=4, D=4 (EQUAL) → [3→4, 8→9, 4→4, 4→3].

2. **V3 (C-D) HIGH → [A0, B+1, C-1, D0]**  
   - Confirmed in step 3: C=4, D=2 (HIGH) → [5→5, 4→5, 4→3, 2→2].

3. **V2 (B-C) HIGH → [A+1, B-1, C0, D-1]**  
   - Confirmed in step 2: B=9, C=4 (HIGH) → [4→5, 9→8, 4→4, 3→2].

4. **V1 (A-B) LOW → [A0, B-1, C0, D+1]**  
   - Confirmed in step 4: A=5, B=9 (LOW) → [5→5, 9→8, 3→3, 2→3].

**Unresolved Cases:**  
- No evidence for V1 (EQUAL or HIGH), V2 (EQUAL or LOW), or V3 (LOW) scenarios.  
- Cannot confirm if these rules apply universally; further testing required.

**Applicability:**  
- These rules apply to the observed conditions in trajectory H10.  
- Other possibilities remain untested and cannot be ruled out.
```
