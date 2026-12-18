---
name: state-prediction-tk09-h17
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules:**  
- **V1 (A-B):**  
  - **LOW (A < B):** Delta = `[0, -1, -1, 0]`  
    *Example:* Trajectory H17 (Step 1: [4,8,4,2] → [4,7,3,2]).  
- **V2 (B-C):**  
  - **HIGH (B > C):** Delta = `[0, +1, -1, +1]`  
    *Example:* Trajectory H17 (Step 2: [4,7,3,2] → [4,8,2,3]).  
- **V3 (C-D):**  
  - **LOW (C < D):** Delta = `[-1, 0, 0, +1]`  
    *Example:* Trajectory H17 (Step 4: [4,7,1,3] → [3,7,1,4]).  

**Unresolved Cases:**  
- **V1 (A-B):**  
  - **HIGH (A > B)** and **EQUAL (A = B)**: No evidence in the provided trajectory.  
- **V2 (B-C):**  
  - **LOW (B < C)** and **EQUAL (B = C)**: No evidence in the provided trajectory.  
- **V3 (C-D):**  
  - **HIGH (C > D)** and **EQUAL (C = D)**: No evidence in the provided trajectory.  

**Observations:**  
- The delta vectors for each valve and comparison case are fixed and apply to **all four tanks** simultaneously.  
- The rules are derived from the given trajectory, but other comparison cases remain untested.  
- The trajectory H17 shows that opening a valve changes **all four tanks** in a predictable pattern based on the comparison case, even if the valve is only connected to two tanks.  

**Note:** This skill applies only to the rules explicitly supported by the provided data. Other scenarios may require additional training.
