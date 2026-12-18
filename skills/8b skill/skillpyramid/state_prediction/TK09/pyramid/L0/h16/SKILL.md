---
name: state-prediction-tk09-h16
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases  

**Supported Rules:**  
- **Valve V2 (B & C):**  
  - **Comparison: LOW (B < C)** → Delta vector: `[0, 0, 0, +1]`  
    *Example:* Trajectory H16, Step 1: B=3, C=6 (LOW) → D increased by 1.  
- **Valve V3 (C & D):**  
  - **Comparison: LOW (C < D)** → Delta vector: `[-1, 0, 0, +1]`  
    *Example:* Trajectory H16, Step 3: C=6, D=12 (LOW) → A decreased by 1, D increased by 1.  

**Unresolved Cases:**  
- **Valve V2 (B & C):**  
  - **Comparison: HIGH (B > C)** or **EQUAL (B = C)** → No observed data to determine delta.  
- **Valve V3 (C & D):**  
  - **Comparison: HIGH (C > D)** or **EQUAL (C = D)** → No observed data to determine delta.  

**Observations:**  
- The trajectory H16 exhausts the budget (4 steps) but fails to reach the goal.  
- All delta applications occur simultaneously and are constrained to `[max(0, before[i] + delta[i])]`.  
- The rules for LOW comparisons are validated, but other cases remain untested.  

**Note:** This skill applies only to the observed LOW cases. Other comparison scenarios require further experimentation.
