---
name: state-prediction-tk09-h04
description: |
  Skill: Valve Delta Rules from Observed Trajectory
---

### Skill: Valve Delta Rules from Observed Trajectory

**Supported Rules:**
- **Valve V1 (A-B):**  
  - **Comparison LOW (A < B):** Delta = `[0, -1, -1, 0]`  
    *Example:* Initial `[4,8,2,6]` → `[4,7,1,6]` (A and B decrease by 0 and 1, C decreases by 1, D unchanged).  

- **Valve V2 (B-C):**  
  - **Comparison HIGH (B > C):** Delta = `[0, +1, -1, +1]`  
    *Example:* Initial `[3,7,1,7]` → `[3,8,0,8]` (B increases by 1, C decreases by 1, D increases by 1).  

- **Valve V3 (C-D):**  
  - **Comparison LOW (C < D):** Delta = `[-1, 0, 0, +1]`  
    *Example:* Initial `[4,7,1,6]` → `[3,7,1,7]` (A decreases by 1, D increases by 1, B and C unchanged).  

**Unresolved Cases:**  
- **Valve V1:** Rules for **EQUAL (A = B)** or **HIGH (A > B)** are not tested.  
- **Valve V2:** Rules for **EQUAL (B = C)** or **LOW (B < C)** are not tested.  
- **Valve V3:** Rules for **EQUAL (C = D)** or **HIGH (C > D)** are not tested.  

**Observations:**  
- The trajectory confirms the delta vectors for the specified cases, but other comparison cases remain untested.  
- The rules are consistent across steps, with deltas applied to all four tanks simultaneously, clamped to zero if negative.  

**Caveats:**  
- A single trajectory cannot establish "always" or "never" rules for untested cases.  
- The rules are derived from the given data, but further experiments would be needed to validate other scenarios.  

**Trajectory ID:** H04  
**Evidence:** The successful completion of the goal with the given delta vectors validates the rules for the tested cases.
