---
name: state-prediction-tk06-h18
description: |
  Skill: Valve Delta Rules from Trajectory H18 with reused delta application logic
---

### Skill: Valve Delta Rules from Trajectory H18

**Supported Rules:**
- **V1 (A & B):**  
  - **LOW (A < B):** Delta = [-1, 0, 0, 0]  
    *Example:* Step 4: A decreases by 1, B unchanged.  
- **V2 (B & C):**  
  - **HIGH (B > C):** Delta = [0, 0, +1, -1]  
    *Examples:* Steps 2, 5, 6: B unchanged, C increases by 1, D decreases by 1.  
- **V3 (C & D):**  
  - **LOW (C < D):** Delta = [0, +1, 0, -1]  
    *Examples:* Steps 1, 3: B increases by 1, D decreases by 1.  

**Unresolved Cases:**  
- **V1:** No data for **EQUAL (A = B)** or **HIGH (A > B)**.  
- **V2:** No data for **EQUAL (B = C)** or **LOW (B < C)**.  
- **V3:** No data for **EQUAL (C = D)** or **HIGH (C > D)**.  

**Observations:**  
- The delta vectors are applied to **all four tanks** simultaneously, regardless of valve assignment.  
- The comparison is always between the two tanks connected to the valve (e.g., V3 compares C and D).  
- The trajectory confirms that **V2's HIGH case** and **V3's LOW case** are consistent across steps.  

**Note:** This skill is limited to the rules derived from H18. Other cases remain untested and could vary.

[reuse skill: apply-delta-vector-based-on-comparison | when: valve action detected | provides: standardized delta application]
