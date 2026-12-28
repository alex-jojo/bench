---
name: state-prediction-tk02-h15
description: |
  **Skill Output:**
---

**Skill Output:**

The supported rules for the valves and comparison cases are as follows:

1. **V1 (A-B):**  
   - **EQUAL** (A = B): Δ = [1, 0, 0, -1]  
     *Example: [3,3,3,5] → [4,3,3,4]*  
   - **HIGH** (A > B): Δ = [-1, 0, -1, +1]  
     *Example: [4,3,3,4] → [3,3,2,5]*  

2. **V2 (B-C):**  
   - **HIGH** (B > C): Δ = [-1, 0, 0, 0]  
     *Example: [3,3,2,5] → [2,3,2,5]*  

3. **V3 (C-D):**  
   - **LOW** (C < D): Δ = [0, 0, -1, 0]  
     *Example: [0,3,1,5] → [0,3,0,5]*  

**Unresolved Cases:**  
- **V3 (LOW):** Step 4 ([2,3,2,5] → [1,3,1,5]) suggests Δ = [-1, 0, -1, 0], conflicting with step 7 ([0,3,1,5] → [0,3,0,5]) which implies Δ = [0, 0, -1, 0]. This discrepancy indicates an inconsistency in the trajectory, possibly due to clamping (e.g., A being clamped to 0 in step 6). The evidence rules out a fixed Δ for V3 in LOW, as the delta varies based on tank values.  

**Applicability:**  
- The rules are validated for V1, V2, and V3 in their respective cases, except for V3's LOW case, which remains unresolved due to conflicting data.  

**Trajectory IDs:**  
- **H15** (steps 1–8).  

**Notes:**  
- The delta vectors are applied to all four tanks simultaneously, with clamping to zero if negative.  
- The inconsistency in V3's LOW case highlights the need for further evidence to resolve the rule.
