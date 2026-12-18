---
name: state-prediction-q04-h14
description: |
  Skill: Rearrangement Rules for Keys Based on Color and Position with Reuse
---

### Skill: Rearrangement Rules for Keys Based on Color and Position

**Supported Rules:**

1. **For K1 (Red):**
   - **Both Left (positions 1-3):** Move both red cards to the right half (positions 4-6). 
   - **Both Right (positions 4-6):** Move both red cards to the left half (positions 1-3). 
   - **Split (one in left, one in right):** [reuse skill: move-right-card-to-left-half-in-split-cases | when: K1 split case | provides: relocates right red card to left half] 

2. **For K3 (Blue):**
   - **Both Right (positions 4-6):** Move both blue cards to the left half (positions 1-3). 
   - **Both Left (positions 1-3):** Move both blue cards to the right half (positions 4-6). 
   - **Split (one in left, one in right):** [reuse skill: move-right-card-to-left-half-in-split-cases | when: K3 split case | provides: relocates right blue card to left half] 

**Applicability:**
- These rules are derived from the observed trajectory (H14) where pressing K1 and K3 systematically rearranged the queue to match the goal. 
- The rules assume that the same key and case (e.g., "both left") consistently apply the same rearrangement rule across all instances.

**Unresolved Cases:**
- **Split Cases for K1 and K3:** The exact mechanism for moving split cards (e.g., K1 moving the right red to the left) is inferred from the trajectory but not explicitly defined. 
- **Interactions with Other Colors:** The rules focus on the target color (K1: red, K3: blue) and do not account for interactions with other colors (e.g., green) in all scenarios.

**Evidence:**
- **Trajectory H14:** The sequence of presses (K1, K3, K3, K1) successfully rearranged the queue to the goal, confirming the rules for both keys. 
- **Intermediate Observations:** The final step (pressing K1) moved the split red cards (positions 1 and 4) to positions 1 and 3, aligning with the "split" rule for K1. 

**Limitations:**
- The rules are based on a single trajectory and may not generalize to all possible states. 
- Untested scenarios (e.g., split cases involving other colors) require further validation. 

This skill supports future tasks by providing a framework for predicting how pressing K1 or K3 will rearrange the queue based on the position of the target color cards.
