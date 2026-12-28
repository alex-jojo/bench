---
name: state-prediction-tk09-h12
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory H12, the following rules are established:  

1. **V1 (A, B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, -1]`  
     *Example: Before [6,9,6,4], after [6,8,5,4].*  

2. **V2 (B, C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[1, -1]`  
     *Example: Before [6,8,6,4], after [6,9,5,5].*  

3. **V3 (C, D):**  
   - **Comparison: HIGH (C > D)** → Delta: `[1, 0]`  
     *Example: Before [6,8,5,4], after [6,8,6,4].*  
   - **Comparison: EQUAL (C = D)** → Delta: `[1, 0]`  
     *Example: Before [6,9,5,5], after [5,8,6,5].*  

**Unresolved Cases:**  
- **V3 (C, D):** The rule for **LOW (C < D)** is untested. No data exists for this comparison case.  

**Evidence Rules Out:**  
- **V3 (C, D):** No rule exists for LOW comparisons, as the trajectory does not include such a case.  

**Notes:**  
- The trajectory’s reward of 0 indicates the goal was not reached, but this does not affect the inferred rules for valve behavior.  
- All changes are applied simultaneously, with tanks capped at 0 if negative.  

**Supported Rules:**  
- V1: LOW → [0, -1]  
- V2: HIGH → [1, -1]  
- V3: HIGH/EQUAL → [1, 0]  

**Untested Possibility:**  
- V3’s behavior for **LOW (C < D)** remains unknown. Future data would clarify this case.
