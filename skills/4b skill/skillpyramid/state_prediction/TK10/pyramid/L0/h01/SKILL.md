---
name: state-prediction-tk10-h01
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory H01, the following rules are established for valve actions and comparison cases:  

1. **V1 (A/B):**  
   - **HIGH (A > B):** Delta [1, 0, 0, 0].  
     *Tested in step 4 (before [6,4,4,7] → after [7,4,4,7]).*  

2. **V2 (B/C):**  
   - **LOW (B < C):** Delta [0, 0, 0, 1].  
     *Tested in step 3 (before [6,4,5,5] → after [6,4,5,6]).*  
   - **EQUAL (B = C):** Delta [0, -1, 0, 1].  
     *Tested in step 5 (before [7,4,4,7] → after [7,3,4,8]).*  

3. **V3 (C/D):**  
   - **EQUAL (C = D):** Delta [1, 1, 0, -1].  
     *Tested in step 1 (before [5,2,6,6] → after [6,3,6,5]).*  
   - **HIGH (C > D):** Delta [0, 1, -1, 0].  
     *Tested in step 2 (before [6,3,6,5] → after [6,4,5,5]).*  

**Unverified Cases:**  
- **V1:** Comparison cases **LOW (A < B)** or **EQUAL (A = B)**.  
- **V2:** Comparison case **HIGH (B > C)**.  
- **V3:** Comparison case **LOW (C < D)**.  

These untested scenarios could produce different deltas, but the trajectory provides no evidence to resolve them. The rules derived from the trajectory are consistent with the observed transitions.
