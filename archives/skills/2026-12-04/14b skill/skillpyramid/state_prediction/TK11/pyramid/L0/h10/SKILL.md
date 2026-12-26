---
name: state-prediction-tk11-h10
description: |
  Skill: Valve Action Effects from Trajectory H10
---

```markdown
### Skill: Valve Action Effects from Trajectory H10

**Observed Rules:**
1. **V1 (A-B):**
   - **EQUAL (A = B):** Decrease A by 1, increase B by 1 (e.g., step 3: [7,7,9,9] → [6,8,9,9]).
   - **LOW (A < B):** Increase A by 1, decrease B by 1, increase D by 1 (e.g., step 4: [6,8,9,9] → [7,7,9,10]).

2. **V2 (B-C):**
   - **LOW (B < C):** Decrease B by 1, increase D by 1 (e.g., step 2: [7,8,9,8] → [7,7,9,9]).

3. **V3 (C-D):**
   - **HIGH (C > D):** Decrease B by 1, decrease C by 1 (e.g., step 1: [7,9,10,8] → [7,8,9,8]).

**Unresolved Cases:**
- V1 effects for **HIGH (A > B)**, V2 effects for **EQUAL (B = C)** or **HIGH (B > C)**, and V3 effects for **EQUAL (C = D)** or **LOW (C < D)** are untested in this trajectory. No evidence rules them out.

**Applicability:**  
These rules apply to the observed conditions in trajectory H10. Other scenarios require further testing.
```
