---
name: state-prediction-q04-h17
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with Reuse of Shared Operation
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **K1 (Red):**
   - **Case: SPLIT (cards in first and second halves):** [reuse skill: move-right-card-to-left-half-in-split-cases | when: K1 SPLIT | provides: move right card to left half]  
     *Example:* Initial positions 3 (R98) and 5 (R21) → After positions 4 (R21) and 6 (R98).  
   - **Case: BOTH_RIGHT:** No clear pattern observed in the trajectory, but swapping first and last elements may indirectly affect red cards.  
     *Note:* This case requires further testing.

2. **K2 (Green):**
   - **Case: BOTH_LEFT (cards in first half):** Swap non-green cards in positions 2 and 4.  
     *Example:* Before: positions 2 (B58) and 4 (R21) → After: positions 2 (R21) and 4 (B58).  
   - **Case: SPLIT:** [reuse skill: move-right-card-to-left-half-in-split-cases | when: K2 SPLIT | provides: move right card to left half]  
     *Note:* This case follows the shared operation for split scenarios.  
   - **Case: BOTH_RIGHT:** No observed effect in the trajectory.  

3. **K3 (Blue):**
   - **Case: BOTH_RIGHT (cards in second half):** Move both cards to the left half.  
     *Example:* Initial positions 4 (B58) and 5 (B42) → After positions 3 (B58) and 4 (B42).  
   - **Case: SPLIT:** [reuse skill: move-right-card-to-left-half-in-split-cases | when: K3 SPLIT | provides: move right card to left half]  
     *Note:* This case follows the shared operation for split scenarios.  
   - **Case: BOTH_LEFT (cards in first half):** Swap cards in positions 1 and 2.  
     *Example:* Before: positions 1 (B42) and 3 (B58) → After: positions 1 (B58) and 2 (B42).  

**Unresolved Cases:**
- **K1 (BOTH_RIGHT):** Observed no direct effect on red cards, but first/last element swaps may be an indirect rule.  
- **K2 (BOTH_RIGHT):** No clear pattern; further evidence needed.  
- **K3 (SPLIT):** No observed effect; potential rule may involve moving one card left.  

**Observations:**
- The trajectory did not reach the goal within the budget, indicating the rules may not fully align with the target state.  
- Key actions depend on the initial positions of the color's cards, with specific swaps or movements for certain cases.  

**Citations:**
- Trajectory H17 steps 1–6 provide direct evidence for the above rules.  
- Untested scenarios (e.g., K1 BOTH_RIGHT) require additional data to confirm.
