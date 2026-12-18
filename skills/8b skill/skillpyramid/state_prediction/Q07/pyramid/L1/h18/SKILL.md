---
name: state-prediction-q07-h18
description: |
  Skill: Card Rearrangement Rules for K1, K2, and K3 with shared operation delegation
---

# Skill: Card Rearrangement Rules for K1, K2, and K3

## Supported Rules
- **K1 (Blue)**:
  - **SPLIT Case**: [reuse skill: card-halves-rearrangement | when: split case | provides: half-swapping]  
    *Example*: Step 2 (blue at 3 and 5 → moved to 4 and 6).
  - **BOTH_RIGHT Case**: Swaps one blue card to the left half (position 2).  
    *Example*: Step 3 (blue at 4 and 6 → B32 moved to 2).
  - **BOTH_LEFT Case**: Moves one blue card to the left half (position 1).  
    *Example*: Step 6 (blue at 2 and 3 → B32 moved to 1).

- **K2 (Red)**:
  - **BOTH_LEFT Case**: Swaps a blue card to the left half (position 1).  
    *Example*: Step 6 (red at 2 and 3 → B32 moved to 1).
  - **BOTH_RIGHT Case**: No observable effect (queue unchanged).  
    *Example*: Step 4 (red at 3 and 4 → no change).

- **K3 (Green)**:
  - **SPLIT Case**: [reuse skill: card-halves-rearrangement | when: split case | provides: half-swapping]  
    *Example*: Step 1 (green at 1 and 5 → moved to 4 and 6).
  - **BOTH_LEFT/BOTH_RIGHT Cases**: No recorded steps to determine rules.

## Unresolved Cases
- **K3 (Green)**:
  - **SPLIT Case**: Behavior inconsistent (step 1: no change; step 5: no change).  
    *Possibility*: May involve swapping green cards with other colors, but evidence is insufficient.

## Notes
- The rules for K3 remain untested due to lack of clear patterns in the trajectory.  
- Some cases (e.g., K1 in BOTH_LEFT) show partial effects, but full rules are not confirmed.  
- Terminal reward was 0, indicating the goal state was not achieved within the budget.
