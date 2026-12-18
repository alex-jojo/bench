---
name: state-prediction-q07-h03
description: |
  Skill: Rearrangement Rules for Keys in Instance Q07 with Reused Card Halves Operation
---

### Skill: Rearrangement Rules for Keys in Instance Q07

**Supported Rules:**
1. **K3 (Green):**
   - **BOTH_LEFT:** Move both Green cards to the right half.  
     *Example:* When Green cards are in positions 1 and 2 (H03 step 2), they are moved to positions 1 and 6.  
   - **BOTH_RIGHT:** Move both Green cards to the left half.  
     *Example:* When Green cards are in positions 5 and 6 (H03 step 4), they are moved to positions 4 and 5.  

2. **K1 (Blue):**
   - **SPLIT:** [reuse skill: card-halves-rearrangement | when: K1 split case | provides: split card movement]  
     *Example:* When Blue cards are in positions 3 (left) and 6 (right) (H03 step 1), the left card (B24) moves to position 5, while B8 remains in 6.  

**Unresolved Cases:**
- **K2 (Red):**  
  - **BOTH_LEFT:** The effect is unclear. In H03 step 3, pressing K2 (Red) when both Red cards are in the left half (positions 2 and 3) results in the Red cards remaining in their positions, but the first card (G79) is replaced by B24 (Blue). This suggests an interaction with other cards or a rule not yet observed.  

**Applicability:**  
- Rules for K1 (SPLIT) and K3 (BOTH_LEFT/BOTH_RIGHT) are consistent across the trajectory.  
- K2’s behavior requires further evidence to determine its exact rearrangement logic.  

**Note:** The terminal reward (0) indicates the goal was not reached within the budget, but the observed transitions provide partial evidence for the keys’ effects.
