---
name: state-prediction-tk05-h10
description: |
  Skill: Valve Action and Comparison Case Effects
---

### Skill: Valve Action and Comparison Case Effects

**Observed Rules from Trajectory H10:**

1. **V3 (C-D) with EQUAL comparison (C = D):**  
   - Change vector: `[0, 0, 0, +1]`  
   - *Evidence:* Steps 1 and 3 (e.g., D increases by 1, others unchanged).

2. **V2 (B-C) with HIGH comparison (B > C):**  
   - Change vector: `[0, 0, +1, 0]`  
   - *Evidence:* Step 2 (C increases by 1, others unchanged).

3. **V3 (C-D) with LOW comparison (C < D):**  
   - Change vector: `[0, -1, +1, +1]`  
   - *Evidence:* Step 4 (B decreases by 1, C and D increase by 1).

**Unresolved Cases:**  
- **V3 (C-D) with HIGH comparison (C > D):** No observed data.  
- **V2 (B-C) with EQUAL or LOW comparisons:** No observed data.  
- **V1 (A-B) in any comparison case:** No observed data.  

**Applicability:**  
These rules apply to the specific comparison cases and valves observed in H10. Other scenarios require further testing. The trajectory confirms that changes can affect tanks not directly tied to the valve (e.g., B in V3's LOW case).  

**Caveat:** A single trajectory cannot establish universal rules. For example, V3's HIGH case or V1's behavior remains untested here.
