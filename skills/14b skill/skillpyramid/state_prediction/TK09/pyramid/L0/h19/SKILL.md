---
name: state-prediction-tk09-h19
description: |
  Skill: Valve Action Rules from Trajectory H19
---

### Skill: Valve Action Rules from Trajectory H19

**Supported Rules:**
1. **V2 (B and C) in LOW (B < C):**  
   - Delta: `[0, 0, 0, +1]`  
   - Observed in steps: 1, 5, 6.  
   - **Effect:** Only D increases by 1.  

2. **V3 (C and D) in LOW (C < D):**  
   - Delta: `[-1, 0, 0, +1]`  
   - Observed in steps: 2, 3.  
   - **Effect:** A decreases by 1, D increases by 1.  

3. **V1 (A and B) in LOW (A < B):**  
   - Delta: `[0, -1, +1, 0]`  
   - Observed in step: 4.  
   - **Effect:** B decreases by 1, C increases by 1.  

4. **V1 (A and B) in EQUAL (A = B):**  
   - Delta: `[0, 0, -1, 0]`  
   - Observed in step: 7.  
   - **Effect:** C decreases by 1.  

**Unresolved Cases:**  
- **V2 in HIGH (B > C):** No data.  
- **V2 in EQUAL (B = C):** No data.  
- **V1 in HIGH (A > B):** No data.  
- **V3 in HIGH (C > D) or EQUAL (C = D):** No data.  

**Applicability:**  
- Use observed rules for their specific comparison cases.  
- Avoid assumptions for untested scenarios (e.g., V2 when B ≥ C).  

**Trajectory Evidence:**  
- Trajectory `H19` confirms the above rules via steps 1–7.  
- No conflicts in observed outcomes.  

**Note:** This skill applies only to the valve-comparison cases explicitly tested in `H19`.
