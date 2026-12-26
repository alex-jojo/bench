---
name: state-prediction-q11-h01
description: |
  Skill: Color Half Reversal and Split Adjustment with Reuse
---

### Skill: Color Half Reversal and Split Adjustment with Reuse

**Rules:**  
- [reuse skill: color-position-swap | when: color and position state | provides: card movement]  
- The rules apply to the specific color assigned to the key (K1: Red, K2: Green, K3: Blue).  
- These effects are consistent across the trajectory, though edge cases (e.g., overlapping positions) may require further testing.  

**Applicability:**  
- The skill delegates to `color-position-swap` for all movement logic, ensuring consistency with the shared atomic operation.  

**Unresolved Cases:**  
- **Split scenarios:** The exact movement of the right-half card (e.g., position 4 vs. 3) depends on context, as seen in step 5.  
- **Overlapping moves:** If multiple keys are used simultaneously or if cards are already in the target half, the rules may need refinement.  

**Evidence:**  
- Trajectory H01 demonstrates the rules for K1 (Red), K2 (Green), and K3 (Blue) in both **BOTH_LEFT**, **BOTH_RIGHT**, and **SPLIT** scenarios.  
- The terminal reward confirms the goal was achieved via these rules within the budget.  

**Note:** This skill is provisional and assumes consistent behavior across all instances. Further testing is required for edge cases.
