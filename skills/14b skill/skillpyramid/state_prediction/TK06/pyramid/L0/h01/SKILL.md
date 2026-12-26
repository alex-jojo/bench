---
name: state-prediction-tk06-h01
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V2 (B-C):**  
  - If **B = C** (EQUAL), apply `[+1, 0, 0, 0]` (A increases by 1).  
  - If **B > C** (HIGH), apply `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).  
- **V3 (C-D):**  
  - If **C > D** (HIGH), apply `[0, +1, -1, +1]` (B increases by 1, C decreases by 1, D increases by 1).  
  - If **C < D** (LOW), apply `[0, +1, 0, -1]` (B increases by 1, D decreases by 1).  
- **V1 (A-B):**  
  - If **A > B** (HIGH), apply `[+1, 0, -1, 0]` (A increases by 1, C decreases by 1).  

**Applicability:**  
These rules are derived from **trajectory H01**, where:  
- V2 was opened during **EQUAL** (B=3, C=3) and **HIGH** (B=5, C=2) comparisons.  
- V3 was opened during **HIGH** (C=3, D=2) and **LOW** (C=2, D=3) comparisons.  
- V1 was opened during **HIGH** (A=11, B=5) comparison.  

**Unresolved Cases:**  
- **V2** when **B < C** (LOW) or **C = D** (EQUAL for V3).  
- **V1** when **A < B** or **A = B**.  

**Observation:**  
The trajectory confirms specific delta vectors for tested comparison cases but does not rule out alternative behaviors for untested scenarios.
