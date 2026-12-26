---
name: state-prediction-q04-h09
description: |
  Skill: Color-based Rearrangement Rules with Reuse
---

## Skill: Color-based Rearrangement Rules with Reuse

### Supported Rules
1. **K1 (Red, R)**: 
   - When **split** (one card in left half, one in right), pressing K1 **swaps the positions** of the two R cards. 
   - *Evidence*: Step 1 (split R at positions 3 and 5 → swapped to 4 and 6), Step 4 (split R at 4 and 6 → swapped to 4 and 6).  
   - *Unresolved*: Conflicting behavior in Step 1 (moved to right) and Step 4 (swapped). May depend on card order or additional context.

2. **K3 (Blue, B)**: 
   - When **both cards in left half**, pressing K3 **moves the leftmost B card to the front**. 
   - *Evidence*: Step 2 (B at 2 and 3 → moved B49 to front).  
   - *Unresolved*: No further examples to confirm consistency.

3. **K2 (Green, G)**: 
   ```text
   [reuse skill: split-case-right-to-left | when: split configuration | provides: move right card to left half]
   ```
   - *Evidence*: Step 3 (G at 2 and 5 → moved G25 to 4).  
   - *Unresolved*: No further examples to confirm consistency.

### Applicability
- **BOTH_LEFT/RIGHT**: Rules for K1, K3, and K2 depend on the color’s position state (split, both left, both right). 
- **Split Case**: K1 swaps cards; K2 moves right card to left; K3 moves left card to front. 

### Unresolved Cases
- **K1’s Split Behavior**: Inconsistent outcomes in Step 1 (moved to right) and Step 4 (swapped). May require more data to confirm the rule. 
- **K3’s Split Case**: No examples of split G or B to infer rules. 
- **K2’s Both Left/Right Cases**: No examples to confirm rules beyond split. 

### Notes
- The trajectory does not reach the goal within the budget (reward 0), indicating the rules may not fully align with the goal state. 
- Actions can leave the queue unchanged (costing an action), but this is not observed in the provided steps.
