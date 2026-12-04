---
name: state-prediction-tk03-h02
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules from Trajectory H02:**
1. **V3 (C-D) when HIGH (C > D):**  
   - **C decreases by 1**, **D remains unchanged**.  
   - *Evidence:* Steps 1–3 (C: 8→7→6→5, D: 4→4→4→4).

2. **V1 (A-B) when EQUAL (A = B):**  
   - **A increases by 1**, **B decreases by 1**.  
   - *Evidence:* Step 4 (A: 4→5, B: 4→3).

3. **V1 (A-B) when HIGH (A > B):**  
   - **A increases by 1**, **B remains unchanged**.  
   - *Evidence:* Step 6 (A: 4→5, B: 2→2).

4. **V2 (B-C) when LOW (B < C):**  
   - **B decreases by 1**, **C increases by 1**.  
   - *Evidence:* Step 5 (B: 3→2, C: 4→5).

**Untested Possibilities:**  
- V1 when LOW (A < B).  
- V2 when HIGH (B > C).  
- V3 when EQUAL (C = D) or LOW (C < D).  

**Applicability:**  
These rules apply to the specific comparison states observed in the trajectory. Other scenarios require further testing.  

**Unresolved Cases:**  
No evidence rules out alternative explanations for untested valve-comparison pairs. For example, V3 might behave differently if C ≤ D.  

**Trajectory ID:** H02.
