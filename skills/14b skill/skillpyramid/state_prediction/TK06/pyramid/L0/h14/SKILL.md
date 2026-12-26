---
name: state-prediction-tk06-h14
description: |
  Skill: Valve Action Rules from Trajectory H14
---

### Skill: Valve Action Rules from Trajectory H14

**Supported Rules:**

1. **V3 (C-D) - LOW (C < D):**  
   - Delta: `[0, +1, 0, -1]`  
   - Observed in steps: 1, 3, 5.  
   - Applies when C is lower than D.

2. **V2 (B-C) - LOW (B < C):**  
   - Delta: `[+1, 0, -1, -1]`  
   - Observed in steps: 2, 4.  
   - Applies when B is lower than C.

3. **V2 (B-C) - HIGH (B > C):**  
   - Delta: `[0, 0, +1, -1]`  
   - Observed in step: 6.  
   - Applies when B is higher than C.

4. **V1 (A-B) - HIGH (A > B):**  
   - Delta: `[+1, 0, -1, +1]`  
   - Observed in step: 7.  
   - Applies when A is higher than B.

**Unresolved Cases:**  
- **EQUAL comparisons** for all valves (V1, V2, V3) are untested.  
- **V1 (A-B) - LOW (A < B)** and **EQUAL** cases are untested.  
- **V2 (B-C) - EQUAL** case is untested.  
- **V3 (C-D) - HIGH (C > D)** and **EQUAL** cases are untested.  

**Evidence:**  
- Trajectory H14 confirms the above rules through consistent changes in steps 1–7.  
- No evidence rules out other possibilities (e.g., EQUAL cases).  

**Applicability:**  
- Use the supported rules for their specific comparison cases.  
- Avoid assuming behavior for untested cases (e.g., EQUAL, unobserved HIGH/LOW).
