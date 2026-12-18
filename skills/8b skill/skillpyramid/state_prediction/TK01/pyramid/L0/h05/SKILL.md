---
name: state-prediction-tk01-h05
description: |
  Skill: Valve Rule Inference from Trajectory Observations
---

### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A and B):**  
  - **EQUAL (A = B):** Delta = [0, +1, 0, 0]  
    *Example:* Step 3: A=6, B=6 → B increases by 1 (A remains 6, B becomes 7).  

- **V2 (B and C):**  
  - **EQUAL (B = C):** Delta = [0, 0, +1, 0]  
    *Example:* Step 1: B=7, C=7 → C increases by 1.  
  - **LOW (B < C):** Delta = [0, -1, +1, -1]  
    *Example:* Step 2: B=7, C=8 → B decreases by 1, C increases by 1, D decreases by 1.  

- **V3 (C and D):**  
  - **HIGH (C > D):** Delta = [+1, 0, +1, 0]  
    *Example:* Step 5: C=10, D=3 → A increases by 1, C increases by 1.  

**Unresolved Cases:**  
- **V1:**  
  - **HIGH (A > B)** and **LOW (A < B)**: No data to infer rules.  
- **V2:**  
  - **HIGH (B > C)**: No data to infer rules.  
- **V3:**  
  - **EQUAL (C = D)** and **LOW (C < D)**: No data to infer rules.  

**Observations:**  
- The trajectory confirms that the delta vector for all four tanks is applied simultaneously. For example, opening V2 in step 2 affects D (delta -1) despite it not being directly connected to V2.  
- The rules derived are consistent with the provided steps, but other comparison cases remain untested.  

**Conclusion:**  
The evidence from the trajectory establishes specific delta vectors for certain comparison cases. However, rules for other scenarios (e.g., V1 with HIGH/LOW, V2 with HIGH, V3 with EQUAL/LOW) are unresolved and require further experimentation.
