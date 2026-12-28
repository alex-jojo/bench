---
name: state-prediction-tk09-h11
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H11 establishes the following rules for valve actions:  
- **V1 (A/B):** When comparison is **EQUAL** (A = B), delta is **[0, 0, -1, 0]** (C decreases by 1).  
- **V2 (B/C):** When comparison is **EQUAL** (B = C), delta is **[-1, 0, +1, 0]** (A decreases by 1, C increases by 1). When comparison is **LOW** (B < C), delta is **[0, 0, 0, +1]** (D increases by 1).  
- **V3 (C/D):** When comparison is **LOW** (C < D), delta is **[-1, 0, 0, 0]** (A decreases by 1).  

**Applicability:**  
These rules align with the observed steps in H11. For example:  
- Step 1 (V2, EQUAL): A→5, C→5 (delta [-1, 0, +1, 0]).  
- Step 2 (V2, LOW): D→9 (delta [0, 0, 0, +1]).  
- Step 3 (V3, LOW): A→4 (delta [-1, 0, 0, 0]).  
- Step 4 (V1, EQUAL): C→4 (delta [0, 0, -1, 0]).  

**Unresolved Cases:**  
- **V2 (B/C) HIGH (B > C):** No evidence.  
- **V3 (C/D) EQUAL (C = D):** No evidence.  
- **V3 (C/D) HIGH (C > D):** No evidence.  
- **V1 (A/B) LOW (A < B):** No evidence.  

**Conclusion:**  
The rules derived from H11 are specific to the tested cases. Other scenarios (e.g., HIGH comparisons) remain untested and require further data. The failure (reward=0) suggests the goal [4,2,7,11] may not be achievable under these rules, but individual steps follow the derived deltas.
