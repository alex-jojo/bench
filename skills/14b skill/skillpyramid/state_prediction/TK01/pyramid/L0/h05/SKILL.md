---
name: state-prediction-tk01-h05
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules from Trajectory H05:**

1. **V1 (A-B):**  
   - **EQUAL (A = B):** B increases by 1 (`[0, +1, 0, 0]`).  
   - *Untested:* HIGH (A > B) or LOW (A < B) cases.  

2. **V2 (B-C):**  
   - **EQUAL (B = C):** C increases by 1 (`[0, 0, +1, 0]`).  
   - **LOW (B < C):** B decreases by 1, C increases by 1, D decreases by 1 (`[0, -1, +1, -1]`).  
   - *Untested:* HIGH (B > C) case.  

3. **V3 (C-D):**  
   - **HIGH (C > D):** A and C increase by 1 (`[+1, 0, +1, 0]`).  
   - *Untested:* EQUAL (C = D) or LOW (C < D) cases.  

**Observations:**  
- Trajectory H05 confirms the above rules via consistent changes in states.  
- Unresolved cases (e.g., V1 with HIGH/LOW, V2 with HIGH, V3 with EQUAL/LOW) remain untested and require further evidence.  

**Note:** A single trajectory cannot establish universal rules; alternative explanations for untested cases are possible.
