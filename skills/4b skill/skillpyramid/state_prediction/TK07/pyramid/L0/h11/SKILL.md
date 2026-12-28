---
name: state-prediction-tk07-h11
description: |
  The skill is derived from the observed trajectory, inferring delta vectors for each valve and comparison case based on the steps provided.
---

The skill is derived from the observed trajectory, inferring delta vectors for each valve and comparison case based on the steps provided. 

**Supported Rules:**
1. **V1 (A/B):**  
   - **HIGH (A > B):** Delta = `[0, -1, +1, 0]`  
     (Step 1: A=10, B=6 → A=10, B=5, C=4, D=3)  

2. **V2 (B/C):**  
   - **HIGH (B > C):** Delta = `[0, 0, -1, 0]`  
     (Step 2: B=5, C=4 → B=5, C=3, D=3)  

3. **V3 (C/D):**  
   - **EQUAL (C = D):** Delta = `[0, +1, +1, 0]`  
     (Step 3: C=3, D=3 → B=6, C=4, D=3)  
   - **HIGH (C > D):** Delta = `[1, -1, +1, 0]`  
     (Step 4: C=4, D=3 → A=11, B=5, C=5, D=3)  

**Unresolved Cases:**  
- **V1 (LOW):** No evidence.  
- **V2 (LOW/EQUAL):** No evidence.  
- **V3 (LOW):** No evidence.  

**Key Observations:**  
- The delta vectors apply to all four tanks, even though valves are assigned to two tanks.  
- The comparison between assigned tanks determines the delta, but the delta vector includes changes to unassigned tanks (e.g., V3 affects B in step 3).  
- The trajectory’s steps confirm the rules for HIGH comparisons but leave other cases untested.  

**Conclusion:**  
The rules for HIGH comparisons are supported, but other cases remain unresolved. The delta vectors are applied universally, not restricted to assigned tanks, as per the observed steps.
