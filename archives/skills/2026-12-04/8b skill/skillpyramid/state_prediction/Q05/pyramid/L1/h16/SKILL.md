---
name: state-prediction-q05-h16
description: |
  Applies color-position rearrangement rules for Q05 instance with delegated operations
---

### Provisional Skill for Instance Q05

**Supported Rules:**
1. **K3 (Green):**
   - **Split (one card in left half, one in right half):** [reuse skill: color-position-rearrangement | when: split | provides: position swap]
   - **Both in right half:** [reuse skill: color-position-rearrangement | when: both_right | provides: move to left]
   - **Both in left half:** [reuse skill: color-position-rearrangement | when: both_left | provides: move to right]

2. **K2 (Red):**
   - **Split (one card in left half, one in right half):** [reuse skill: color-position-rearrangement | when: split | provides: position swap]
   - **Both in left half:** [reuse skill: color-position-rearrangement | when: both_left | provides: move to right]

3. **K1 (Blue):**
   - **Both in left half:** [reuse skill: color-position-rearrangement | when: both_left | provides: move to right]
   - **Split (one card in left half, one in right half):** [reuse skill: color-position-rearrangement | when: split | provides: position swap]

**Unresolved Cases:**
- **K1 (Blue) when split:** No observed example. Could involve moving cards to the right half or swapping with other cards.  
- **K3 (Green) when both in left half:** Observed in step 6, but the rule (moving left card to right) is inferred, not explicitly tested.  

**Evidence:**
- Trajectory H16 demonstrates consistent patterns for K2 and K3, while K1's behavior is less clear due to limited data.  
- The terminal reward of 0 indicates the goal was not achieved within the budget, but the steps provide critical insights into key interactions.  

**Applicability:**  
These rules apply to the observed cases in H16. Untested scenarios (e.g., K1 split, K3 both left) require further exploration.
