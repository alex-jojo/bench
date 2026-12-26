---
name: state-prediction-tk09-h01
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes the following rules for valve effects based on tank comparisons:  

- **V1 (A and B):**  
  - **LOW (A < B):** B decreases by 1 (e.g., step 4: [1,2,3,11] → [1,1,2,11]).  
  - **EQUAL (A = B):** No change (e.g., step 5: [1,1,2,11] → [1,1,1,11]).  

- **V2 (B and C):**  
  - **EQUAL (B = C):** C increases by 1 (e.g., step 1: [3,2,2,9] → [2,2,3,9]).  
  - **LOW (B < C):** No change (e.g., step 3: [1,2,3,11] → [1,2,3,11]).  

- **V3 (C and D):**  
  - **LOW (C < D):** D increases by 1 (e.g., step 2: [2,2,3,9] → [1,2,3,10]).  

**Unverified Cases:**  
- **V1 (HIGH):** No data; could involve A or B changes (e.g., A increases, B decreases).  
- **V2 (HIGH):** No data; could involve B or C changes (e.g., B decreases, C increases).  
- **V3 (HIGH or EQUAL):** No data; could involve C or D changes (e.g., D decreases, C increases).  

**Notes:**  
- The recorded attempt (ID: H01) successfully reaches the goal, confirming the rules for LOW comparisons.  
- All changes are applied simultaneously, and tanks are capped at zero if negative.  
- Untested scenarios (e.g., HIGH comparisons) remain unresolved and require further evidence.
