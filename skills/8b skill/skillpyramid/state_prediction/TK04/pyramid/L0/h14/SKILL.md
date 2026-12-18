---
name: state-prediction-tk04-h14
description: |
  Skill: Valve Rule Inference from Trajectory H14
---

### Skill: Valve Rule Inference from Trajectory H14

**Supported Rules**  
Based on trajectory H14, the following valve behavior rules are confirmed:  

- **V1 (A-B):**  
  - **LOW (A < B):** Δ = [0, +1, 0, 0]  
    *Example:* Step 2 (A=6, B=8 → 6 < 8 → ΔB=+1, others unchanged).  

- **V2 (B-C):**  
  - **LOW (B < C):** Δ = [0, 0, 0, +1]  
    *Example:* Step 1 (B=8, C=12 → 8 < 12 → ΔD=+1).  

- **V3 (C-D):**  
  - **HIGH (C > D):** Δ = [0, -1, 0, +1]  
    *Example:* Step 3 (C=12, D=4 → 12 > 4 → ΔB=-1, ΔD=+1).  

**Unresolved Cases**  
Other comparison cases (EQUAL, HIGH for V1/V2, or LOW/HIGH for V3) are **untested** and not observed in this trajectory. For example:  
- V1 with **HIGH (A > B)** or **EQUAL (A = B)**.  
- V2 with **EQUAL (B = C)** or **HIGH (B > C)**.  
- V3 with **EQUAL (C = D)** or **LOW (C < D)**.  

**Observations**  
- The trajectory’s final state **[6,7,12,8]** fails to reach the goal **[6,9,12,7]**, indicating the budget (7 steps) was insufficient.  
- All rule applications in the trajectory are consistent with the delta vectors derived from the observed comparisons.  

**Note**  
This skill applies only to the specific cases observed in H14. Other scenarios may require additional data.
