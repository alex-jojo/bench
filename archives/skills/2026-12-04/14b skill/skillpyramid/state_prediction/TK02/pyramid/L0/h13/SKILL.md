---
name: state-prediction-tk02-h13
description: |
  Skill: Valve Adjustment Rules Based on Tank Comparisons
---

### Skill: Valve Adjustment Rules Based on Tank Comparisons

**Observed Rules from Trajectory H13:**

1. **V1 (A-B):**
   - **A > B (HIGH):** Decrease A by 1.
   - **A == B (EQUAL):** Increase A by 1.
   - **A < B (LOW):** Increase B by 1.

   *Evidence:*  
   - Step 3: A=7, B=6 (HIGH) → A decreases to 6.  
   - Step 4: A=6, B=6 (EQUAL) → A increases to 7.  

2. **V2 (B-C):**
   - **B > C (HIGH):** Decrease B by 1.
   - **B == C (EQUAL):** Increase C by 1.
   - **B < C (LOW):** Decrease C by 1.

   *Evidence:*  
   - Step 1: B=6, C=6 (EQUAL) → C increases to 7.  
   - Step 6: B=6, C=5 (HIGH) → B decreases to 5.  
   - *Inconsistency:* Step 5 (B=6, C=5) shows no B/C change, but A (unaffected by V2) decreases. This may indicate a data error or untested edge case.*

3. **V3 (C-D):**
   - **C < D (LOW):** Decrease C by 1.
   - **C == D (EQUAL):** Increase D by 1.
   - **C > D (HIGH):** Increase D by 1.

   *Evidence:*  
   - Step 2: C=7, D=9 (LOW) → C decreases to 6.  

**Unresolved Case:**  
- Step 5 (V2 opened with B=6, C=5) shows A (unaffected by V2) decreasing by 1. This contradicts the valve assignment rules, suggesting either a data inconsistency or an untested scenario where other tanks might be affected.  

**Applicability:**  
These rules are supported by the trajectory’s majority of steps. However, step 5’s outcome remains unexplained under the current model, requiring further validation.
