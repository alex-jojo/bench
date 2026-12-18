---
name: state-prediction-tk09-h14
description: |
  Skill: Valve Delta Rules Based on Comparison Cases
---

### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
- **V1 (A and B):**
  - **LOW (A < B):** Delta = `[0, -1, 0, 0]` (B decreases by 1, others unchanged).  
    *Evidence:* Trajectory steps 2 and 3 show B decreasing from 8→7→6 when A < B.  
- **V2 (B and C):**
  - **HIGH (B > C):** Delta = `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).  
    *Evidence:* Trajectory step 4 shows B increasing from 6→7 and C decreasing from 5→4.  
- **V3 (C and D):**
  - **HIGH (C > D):** Delta = `[0, 0, +1, 0]` (C increases by 1, D unchanged).  
    *Evidence:* Trajectory steps 1, 5, and 6 show C increasing from 6→7→6→5→6 when C > D.  

**Unresolved Cases:**
- **V1 (A and B):**  
  - **EQUAL (A = B)** and **HIGH (A > B)**: No observed data.  
- **V2 (B and C):**  
  - **EQUAL (B = C)** and **LOW (B < C)**: No observed data.  
- **V3 (C and D):**  
  - **EQUAL (C = D)** and **LOW (C < D)**: No observed data.  

**Observations:**  
- The trajectory exhausts the budget (7 steps) without reaching the goal, indicating no rule violations in the steps taken.  
- All delta applications are consistent with the observed state transitions.  

**Note:** This skill applies only to the tested cases. Untested scenarios (e.g., EQUAL comparisons) may have different deltas, which cannot be inferred from the provided evidence.
