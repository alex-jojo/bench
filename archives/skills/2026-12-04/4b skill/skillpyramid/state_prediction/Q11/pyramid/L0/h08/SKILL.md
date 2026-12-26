---
name: state-prediction-q11-h08
description: |
  Skill: Key Press Swaps Color Cards with Opposite Half
---

```markdown
# Skill: Key Press Swaps Color Cards with Opposite Half

## Supported Rules
- **Color Swap Rule**: When pressing a key (K1, K2, or K3), the two cards of the assigned color are swapped with the two cards in the **opposite half** of the queue.  
  - If both color cards are in the **left half (positions 1–3)**, they are swapped with the two cards in the **right half (positions 4–6)**.  
  - If both color cards are in the **right half**, they are swapped with the two cards in the **left half**.  
  - If color cards are **split** (one in each half), they are swapped with the **left and right halves** (e.g., one card in each half is swapped with the other half's cards).  

## Applicability
- **K1 (R)**: Swapped R cards with right-half cards in steps 1, 3, and 4.  
- **K2 (G)**: Swapped G cards with left-half cards in step 2.  
- **K3 (B)**: Swapped B cards with left-right halves in step 5.  

## Unresolved Cases
- **Untested Possibility**: The rule assumes the two cards in the opposite half are always available for swapping. If the opposite half contains only one card of the target color, the rule may fail.  
- **Alternative Explanation**: The "swap" could involve reordering the color cards within the queue, not necessarily swapping with external cards. However, the observed outcomes align with the swap rule.  

## Evidence
- **Trajectory H08**: All steps follow the color-opposite-half swap rule, leading to the goal state.  
- **Terminal Reward**: Achieved within budget (8 steps), confirming the rule's validity in this case.  

## Conclusion
The skill is validated by the trajectory, but further testing is needed for edge cases (e.g., overlapping colors, non-opposite-half swaps).  
```
