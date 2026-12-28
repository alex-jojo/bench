---
name: state-prediction-tk03-h10
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed trajectory establishes the following rules for valve **V2**:  
- **Comparison Case: EQUAL** (B = C): Delta vector is **[-1, 0, -1, 0]**.  
  - Applied to [2,3,3,7] → [1,3,2,7].  
- **Comparison Case: HIGH** (B > C): Delta vector is **[0, 0, 0, +1]**.  
  - Applied to [1,3,2,7] → [1,3,2,8], then repeated to reach [1,3,2,10].  

**Rules Supported:**  
- **V2, EQUAL → [-1, 0, -1, 0]** (confirmed by trajectory step 1).  
- **V2, HIGH → [0, 0, 0, +1]** (confirmed by steps 2–4).  

**Unresolved Cases:**  
- **V2, LOW** (B < C): No evidence in the trajectory.  
- **Other valves (V1, V3)**: No data to infer their rules.  

**Evidence Rules Out:**  
- **V2, HIGH → [0, 0, -1, +1]**: Contradicted by consistent D-only increases in steps 2–4.  

**Trajectory ID:** H10.  
**Observations:** The delta vector for V2 depends on the comparison between B and C, with EQUAL triggering A and C decreases, and HIGH triggering D increases.
