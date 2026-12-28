---
name: state-prediction-tk02-h05
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory confirms the following rules for valves V2 and V3 based on observed comparisons:  

1. **V2 (B and C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[-1, 0, 0, 0]`.  
     *Example:* In step 1, B=10, C=7 (HIGH) → A decreases by 1, others unchanged.  

2. **V3 (C and D):**  
   - **Comparison: EQUAL (C = D)** → Delta: `[-1, -1, +1, 0]`.  
     *Example:* In step 2, C=7, D=7 (EQUAL) → A and B decrease by 1, C increases by 1.  
   - **Comparison: HIGH (C > D)** → Delta: `[0, 0, +1, 0]`.  
     *Example:* In steps 3–4, C=8/9, D=7 (HIGH) → C increases by 1.  

**Unresolved Cases:**  
- **V3 (C < D, LOW):** No data to infer delta.  
- **V2 (B < C, LOW):** No data to infer delta.  
- **V1 (A and B):** Not used in the trajectory, rules unknown.  

**Evidence:**  
- Trajectory ID: `H05`  
- Steps: V2 (HIGH) → V3 (EQUAL, HIGH) → V3 (HIGH) → V3 (HIGH).  
- Confirmed deltas for V2 and V3 under specific comparison cases.  

**Untested Possibility:**  
If V3 is opened with C < D (LOW), the delta could vary (e.g., `[0, -1, 0, +1]`), but this remains unverified.  

**Resolutions:**  
- The rules for V2 and V3 are supported by the trajectory.  
- Other valves (V1) and untested comparisons (e.g., V3 with LOW) require further evidence.
