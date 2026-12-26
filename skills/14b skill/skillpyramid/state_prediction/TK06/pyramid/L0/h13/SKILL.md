---
name: state-prediction-tk06-h13
description: |
  Skill: Valve Action Effects from Observed Trajectory H13
---

### Skill: Valve Action Effects from Observed Trajectory H13

**Supported Rules:**
- **V1 (A-B):**  
  - **HIGH (A > B):** `[+1, 0, -1, +1]` (observed in steps 2 and 6).  
- **V2 (B-C):**  
  - **LOW (B < C):** `[+1, 0, -1, -1]` (step 1).  
  - **EQUAL (B = C):** `[+1, 0, 0, 0]` (step 3).  
  - **HIGH (B > C):** `[0, 0, +1, -1]` (step 5).  
- **V3 (C-D):**  
  - **LOW (C < D):** `[0, +1, 0, -1]` (step 4).  

**Applicability:**  
These deltas apply to the observed comparison cases in the trajectory. For example, V2’s HIGH case (B > C) caused C to increase and D to decrease when B was higher than C.  

**Unresolved Cases:**  
- **V1:** No observations for EQUAL (A = B) or LOW (A < B).  
- **V3:** No observations for EQUAL (C = D) or HIGH (C > D).  
- **V2:** While HIGH, LOW, and EQUAL cases are covered, further testing could confirm consistency.  

**Evidence:**  
- Trajectory H13 confirms the above rules for the tested cases.  
- Unobserved cases (e.g., V1’s LOW or V3’s HIGH) remain untested and cannot be ruled out.  

**Note:** A single trajectory cannot establish universal rules, but these deltas are consistent with the observed steps. Future tasks should test unobserved scenarios.
