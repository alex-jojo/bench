---
name: state-prediction-tk08-h02
description: |
  Skill: Valve Action Effects Based on Trajectory H02
---

### Skill: Valve Action Effects Based on Trajectory H02

**Supported Rules:**
- **V1 (A-B)**: When **A is LOW** compared to B (A < B), apply delta `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
- **V2 (B-C)**:  
  - If **B is EQUAL** to C (B = C), apply delta `[-1, -1, 0, 0]` (A and B decrease by 1).  
  - If **B is LOW** compared to C (B < C), apply delta `[0, -1, 0, 0]` (B decreases by 1).  
- **V3 (C-D)**: When **C is HIGH** compared to D (C > D), apply delta `[-1, 0, 0, -1]` (A and D decrease by 1).  

**Unresolved Cases:**  
- V1 behavior for **EQUAL** (A = B) or **HIGH** (A > B) comparisons.  
- V2 behavior for **HIGH** (B > C) comparisons.  
- V3 behavior for **EQUAL** (C = D) or **LOW** (C < D) comparisons.  

**Evidence:**  
- Trajectory H02 confirms the above rules through steps 1 (V2 EQUAL), 2 (V1 LOW), 3 (V3 HIGH), and 4 (V2 LOW).  
- Other scenarios remain untested and may differ.  

This skill applies to the specific conditions observed in H02.
