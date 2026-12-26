---
name: state-prediction-tk12-h15
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules from Trajectory H15:**
1. **V1 (A-B comparison):**  
   - **HIGH (A > B):** Applies delta `[-1, 0, +1, -1]` to tanks [A, B, C, D].  
     *Evidence:* Step 1 and 3 (before states [8,5,8,7] and [7,6,8,6] → after states [7,5,9,6] and [6,6,9,5]).  

2. **V3 (C-D comparison):**  
   - **HIGH (C > D):** Applies delta `[0, +1, -1, 0]` to tanks [A, B, C, D].  
     *Evidence:* Steps 2, 5–8 (before states [7,5,9,6], [6,6,10,4], etc. → after states [7,6,8,6], [6,7,9,4], etc.).  

3. **V2 (B-C comparison):**  
   - **LOW (B < C):** Applies delta `[0, 0, +1, 0]` to tanks [A, B, C, D].  
     *Evidence:* Step 4 (before [6,6,9,4] → after [6,6,10,4]).  

**Unresolved Cases:**  
- **V1 EQUAL (A = B):** No observations.  
- **V1 LOW (A < B):** No observations.  
- **V2 HIGH (B > C):** No observations.  
- **V2 EQUAL (B = C):** No observations.  
- **V3 EQUAL (C = D):** No observations.  
- **V3 LOW (C < D):** No observations.  

**Application:**  
Use the observed deltas for the tested comparison cases. Avoid assuming rules for untested scenarios (e.g., V1 EQUAL or V3 LOW). For example, if V1 is HIGH, apply `[-1, 0, +1, -1]` to all tanks. If V2 is LOW, apply `[0, 0, +1, 0]`. Unseen cases remain untested.  

**Trajectory ID:** H15.
