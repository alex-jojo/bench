---
name: state-prediction-tk03-h15
description: |
  Skill: Valve Delta Rules from Trajectory H15
---

```markdown
### Skill: Valve Delta Rules from Trajectory H15

**Supported Rules:**
- **V1 (A/B):**  
  - **HIGH (A > B):** Delta [1, 0, 0, 0] (A increases by 1, B unchanged).  
    *Observed in steps 2–5 (e.g., [9,8] → [10,8], [12,8] → [13,8]).*
- **V2 (B/C):**  
  - **LOW (B < C):** Delta [0, -1, +1, 0] (B decreases by 1, C increases by 1).  
    *Observed in step 6 ([8,9] → [7,10]).*
- **V3 (C/D):**  
  - **HIGH (C > D):** Delta [0, 0, -1, 0] (C decreases by 1, D unchanged).  
    *Observed in steps 1 and 8 ([10,7] → [9,7], [10,7] → [9,7]).*

**Unresolved Cases:**
- **V1:** LOW (A < B), EQUAL (A = B).  
- **V2:** HIGH (B > C), EQUAL (B = C).  
- **V3:** LOW (C < D), EQUAL (C = D).  

**Evidence:**  
- Trajectory H15 confirms deltas for HIGH cases of V1, V2 (LOW), and V3 (HIGH).  
- No evidence for other comparison cases, so rules for those remain untested.  
- All changes apply simultaneously, with tanks clamped to ≥0.  
```
