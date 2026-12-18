---
name: state-prediction-q07-h04
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with shared card movement
---

## Skill: Rearrangement Rules for Keys K1, K2, K3 with shared card movement

### Supported Rules
- **K1 (Blue)**:  
  - [reuse skill: card-halves-rearrangement | when: split case | provides: half swap]  
  - *Applicability*: When one Blue card is in the left half (positions 1-3) and the other in the right (positions 4-6).  
  - *Example*: Step 2 (split: positions 1 and 4 → moved right B to position 3). Step 4 (split: positions 1 and 6 → moved right B to position 5). Step 5 (split: positions 1 and 5 → moved right B to position 4).  

- **K2 (Red)**:  
  - **Both Right**: Swap the two Red cards to positions 3 and 5.  
  - *Applicability*: When both Red cards are in the right half (positions 4-6).  
  - *Example*: Step 1 (positions 4 and 6 → moved to 3 and 5).  

- **K3 (Green)**:  
  - [reuse skill: card-halves-rearrangement | when: split case | provides: half swap]  
  - *Applicability*: When one Green card is in the left half (positions 1-3) and the other in the right (positions 4-6).  
  - *Example*: Step 3 (split: positions 2 and 5 → moved right G to position 3). Step 6 (split: positions 2 and 6 → moved right G to position 3).  

### Unresolved Cases
- **K2 (Red)**: When both Red cards are in the right half but already in positions 3 and 5 (e.g., step 6), the action has no effect. This suggests the rule may only apply once or depends on prior states.  
- **K1 (Blue)**: The movement of the right Blue card to positions 3, 5, and 4 in different steps implies a dynamic pattern, but the exact logic (e.g., "next available position") is not fully specified.  

### Evidence
- **Trajectory H04**: The sequence of key presses and queue changes aligns with the above rules, culminating in the goal state.  
- **Terminal Reward**: The reward of 1 confirms the rules enabled reaching the goal within the budget.
