---
name: state-prediction-tk05-h08
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Observed Rules from Trajectory H08:**

1. **V1 (A-B):**  
   - **When A = B (EQUAL):** Decrease A by 1.  
   - *Example:* Step 1 and 3: A decreased by 1 when A=B.  
   - *Untested:* Effects for A > B or A < B.

2. **V2 (B-C):**  
   - **When B < C (LOW):** Increase A and C by 1.  
   - *Example:* Steps 4 and 5: A and C increased by 1 when B < C.  
   - *Untested:* Effects for B = C or B > C.

3. **V3 (C-D):**  
   - **When C > D (HIGH):** Decrease B and D by 1 (D ≥ 0).  
   - *Example:* Steps 2, 6, and 7: B and D decreased by 1 (D clamped at 0).  
   - *Untested:* Effects for C = D or C < D.

**Applicability:**  
These rules are supported by the trajectory's observed actions. Other comparison cases (e.g., V1 for A ≠ B, V2 for B ≥ C, V3 for C ≤ D) are untested and cannot be ruled out.
