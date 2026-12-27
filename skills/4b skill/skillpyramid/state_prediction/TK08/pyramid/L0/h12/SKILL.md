---
name: state-prediction-tk08-h12
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory H12, the following rules are supported:  

1. **Valve V1 (A/B):**  
   - **Comparison Case LOW (A < B):** Delta = [0, -1, 0, +1].  
     - Example: Step 2 (before [5,8,3,1] → after [5,7,3,2]).  
   - **Comparison Case EQUAL (A = B):** Delta = [1, -1, -1, 0].  
     - Example: Step 5 (before [6,6,3,3] → after [7,5,2,3]).  

2. **Valve V3 (C/D):**  
   - **Comparison Case HIGH (C > D):** Delta = [-1, 0, 0, -1].  
     - Example: Step 1 (before [6,8,3,2] → after [5,8,3,1]).  
   - **Comparison Case EQUAL (C = D):** Delta = [1, 0, 0, 0].  
     - Example: Step 4 (before [5,6,3,3] → after [6,6,3,3]).  

**Unresolved Cases:**  
- **Valve V2 (B/C):** No data in the trajectory to determine its rules.  
- **Valve V1 (HIGH comparison):** No evidence for A > B scenarios.  
- **Valve V3 (LOW comparison):** No evidence for C < D scenarios.  

**Evidence Rules Out:**  
- **V1 with HIGH comparison (A > B):** No observed cases to confirm or deny behavior.  
- **V3 with LOW comparison (C < D):** No observed cases to confirm or deny behavior.  

**Notes:**  
The delta vectors are applied to all four tanks simultaneously, even if the valve only connects to two tanks. This approach aligns with the trajectory’s step 4, where V3’s delta [1, 0, 0, 0] affects all tanks. The skill is derived solely from the provided trajectory and does not assume external rules.
