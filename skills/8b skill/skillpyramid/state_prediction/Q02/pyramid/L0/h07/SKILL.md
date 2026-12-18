---
name: state-prediction-q02-h07
description: |
  Skill: Rearrangement Rules for Keys K1, K2, and K3
---

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, and K3

## Supported Rules
- **K1 (Blue)**:
  - **BOTH_LEFT**: Move the left blue card to the end of the queue.  
    *Example*: Initial positions [1, 2] → After move: [3, 5] (from trajectory step 3).
  - **SPLIT**: Move both blue cards to the front, with the right card first, then the left.  
    *Example*: Initial positions [1, 4] → After move: [1, 2] (from trajectory step 1).

- **K2 (Green)**:
  - **BOTH_LEFT**: Move the right green card to the end of the queue.  
    *Example*: Initial positions [1, 2] → After move: [1, 6] (from trajectory step 4).
  - **SPLIT**: Move the right green card to position 3.  
    *Example*: Initial positions [1, 6] → After move: [1, 3] (from trajectory step 5).

## Unresolved Cases
- **K1 (BOTH_RIGHT)**: No observed cases; rules for moving both blue cards in the right half (positions 4–6) are untested.
- **K2 (BOTH_RIGHT)**: No observed cases; rules for moving both green cards in the right half (positions 4–6) are untested.
- **K3 (Red)**: No actions recorded in the trajectory; rules for red cards remain unknown.

## Observations
- The trajectory achieves the goal via K1 and K2 presses, confirming the rules for their observed cases.
- Unresolved rules for K1/BOTH_RIGHT, K2/BOTH_RIGHT, and K3 are not ruled out but lack evidence.
```
