---
name: state-prediction-tk07-h20
description: |
  **Skill Output:**
---

**Skill Output:**  
The supported rules for valve operations are derived from the trajectory "H20" (ID: H20).  

1. **Valve V1 (A-B):**  
   - **Comparison: HIGH (A > B):** Delta vector `[0, -1, +1, 0]`.  
     - Example: Step 2 (before [9,4,4,7], after [9,3,5,7]).  

2. **Valve V2 (B-C):**  
   - **Comparison: EQUAL (B = C):** Delta vector `[-1, 0, 0, +1]`.  
     - Example: Step 1 (before [10,4,4,6], after [9,4,4,7]).  
   - **Comparison: LOW (B < C):** Delta vector `[-1, +1, -1, 0]`.  
     - Example: Step 3 (before [9,3,5,7], after [8,4,4,7]).  

3. **Valve V3 (C-D):**  
   - **Comparison: LOW (C < D):** Delta vector `[0, -1, 0, 0]`.  
     - Example: Step 4 (before [8,4,4,7], after [8,3,4,7]).  

**Unresolved Cases:**  
- **V1:** No data for EQUAL (A = B) or LOW (A < B).  
- **V2:** No data for HIGH (B > C).  
- **V3:** No data for EQUAL (C = D) or HIGH (C > D).  

**Evidence:**  
- Trajectory H20 confirms the rules for V1 (HIGH), V2 (EQUAL, LOW), and V3 (LOW).  
- No evidence rules out alternative scenarios for unresolved cases.  

**Conclusion:**  
The rules for V1 (HIGH), V2 (EQUAL, LOW), and V3 (LOW) are supported by the trajectory. Other cases remain untested and cannot be generalized.
