---
name: state-prediction-tk04-h09
description: |
  Skill: Valve Rule Inference from Trajectory H09
---

### Skill: Valve Rule Inference from Trajectory H09

**Supported Rules:**
- **V1 (A-B):**  
  - **LOW (A < B):** Δ = [0, +1, 0, 0]  
    *Example:* Step 1 (before [4,8,8,4] → after [4,9,8,4]).  
- **V2 (B-C):**  
  - **HIGH (B > C):** Δ = [1, -1, 1, 0]  
    *Example:* Step 2 (before [4,9,8,4] → after [5,8,9,4]).  
  - **EQUAL (B = C):** Δ = [0, +1, +1, 0]  
    *Example:* Step 6 (before [5,9,9,5] → after [5,10,10,5]).  
- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [0, -1, 0, +1]  
    *Example:* Step 5 (before [5,10,9,4] → after [5,9,9,5]).  

**Unresolved Cases:**  
- **V1:** No data for **HIGH (A > B)** or **EQUAL (A = B)**.  
- **V2:** No data for **LOW (B < C)**.  
- **V3:** No data for **EQUAL (C = D)** or **LOW (C < D)**.  

**Observations:**  
- The rules are derived from the trajectory's steps, where each valve's delta vector is applied to all four tanks simultaneously.  
- Untested scenarios (e.g., V2 in LOW) could yield different deltas, but the evidence does not rule them out.  
- The trajectory successfully reaches the goal, confirming the rules' validity for observed cases.  

**Applicability:**  
- Use these rules when the comparison case matches the observed scenarios. For untested cases, further experimentation is required.
