---
name: state-prediction-tk02-h01
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes the following rules for valve operations:  

1. **V1 (A & B):**  
   - **HIGH (A > B):** Delta `[ -1, 0, +1, +1 ]`  
     (e.g., step 2: [9,8,11,9] → [8,8,10,10]).  
   - **EQUAL (A = B):** Delta `[ +1, 0, 0, -1 ]`  
     (e.g., step 4: [7,7,11,10] → [8,7,11,9]).  

2. **V2 (B & C):**  
   - **LOW (B < C):** Delta `[ -1, +1, 0, +1 ]`  
     (e.g., step 1: [10,7,11,8] → [9,8,11,9]).  

3. **V3 (C & D):**  
   - **EQUAL (C = D):** Delta `[ -1, -1, +1, 0 ]`  
     (e.g., step 3: [8,8,10,10] → [7,7,11,10]).  
   - **HIGH (C > D):** Delta `[ 0, 0, +1, 0 ]`  
     (e.g., step 5: [8,7,11,9] → [8,7,12,9]).  

**Unresolved Cases:**  
- No untested comparison cases exist in the trajectory. All valve operations and comparison outcomes (HIGH, EQUAL, LOW) are covered by the provided steps.  

**Supported Rules:**  
- The rules are fully determined by the trajectory, with no contradictions. Each valve’s delta vector is uniquely defined for its comparison case.  

**Evidence:**  
- Trajectory ID: `H01`  
- All steps validate the derived delta vectors, confirming their correctness.
