---
name: state-prediction-tk03-h09
description: |
  **Skill:**
---

**Skill:**  
Based on trajectory H09, the following rules are supported:  

1. **Valve V1 (A/B):**  
   - **EQUAL (A == B):** Delta [1, -1, 0, 0].  
     - Example: Before [7,7,5,6], after [8,6,5,6].  
   - **HIGH (A > B):** Delta [1, 0, 0, 0].  
     - Example: Before [8,6,4,6], after [9,6,4,6].  

2. **Valve V3 (C/D):**  
   - **EQUAL (C == D):** Delta [0, 0, -1, 0].  
     - Example: Before [8,7,6,6], after [7,7,5,6].  
   - **LOW (C < D):** Delta [0, 0, +1, 0].  
     - Example: Before [7,7,5,6], after [7,7,6,6].  

**Unresolved Cases:**  
- **Valve V2 (B/C):** No steps in the trajectory use V2, so its rules cannot be inferred.  
- **Other Comparison Cases:** No evidence for V1/V3 in "HIGH" or "LOW" scenarios beyond the observed cases.  

**Evidence:**  
- Trajectory H09 confirms consistency in V1 and V3 deltas for the tested comparison cases.  
- No contradictions in the observed steps.  

**Unverified Possibilities:**  
- V2's behavior (e.g., for B/C comparisons) remains unknown.  
- Other valves (e.g., V2) may have rules not tested here.  

**Note:** A single example cannot establish universal rules, but the observed steps support the derived delta vectors for V1 and V3.
