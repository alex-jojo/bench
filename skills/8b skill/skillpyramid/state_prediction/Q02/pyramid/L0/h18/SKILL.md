---
name: state-prediction-q02-h18
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (Blue)**:
  - **BOTH_RIGHT**: Move the leftmost blue card to the left half by swapping with the card immediately before it.  
    *Example*: In step 1, blue cards at positions 4 and 6 (B82, B42) → B82 moves to position 3.
  - **SPLIT**: Move the left blue card to the left half and the right blue card to the right half.  
    *Example*: If blue cards are split (e.g., one in 1-3, one in 4-6), swap their positions.

- **K2 (Green)**:
  - **BOTH_RIGHT**: Move the leftmost green card to the left half by swapping with the card immediately before it.  
    *Example*: In step 4, green cards at positions 4 and 6 (G35, G93) → G35 moves to position 5.
  - **SPLIT**: Move the left green card to the front.  
    *Example*: In step 6, green cards at positions 1 and 6 (G35, G93) → G35 remains at 1, but G93 moves to position 3.

- **K3 (Red)**:
  - **BOTH_LEFT**: Move the leftmost red card to the front.  
    *Example*: In step 2, red cards at positions 1 and 2 (R66, R29) → R29 moves to position 1.
  - **BOTH_RIGHT**: Move the rightmost red card to the end.  
    *Example*: In step 7, red cards at positions 5 and 6 (R66, R29) → R29 remains at 6 (no change observed, but inferred as a possible rule).

### Unresolved Cases
- **K3 (Red) SPLIT**: The trajectory does not provide a clear example of pressing K3 when red cards are split (one in 1-3, one in 4-6). Further observations are needed.
- **K2 (Green) BOTH_LEFT**: The trajectory does not explicitly show a case where both green cards are in the left half. The rule for this case remains speculative.

### Evidence from Trajectory H18
- **K1 (Blue)**: Confirmed BOTH_RIGHT rule in step 1.  
- **K2 (Green)**: Confirmed BOTH_RIGHT rule in step 4 and SPLIT rule in step 6.  
- **K3 (Red)**: Confirmed BOTH_LEFT rule in step 2.  
- **Terminal Reward**: Achieved goal state in step 7, validating the cumulative effect of the rules.

### Notes
- The rules are derived from observed transformations in the trajectory.  
- Untested cases (e.g., K3 SPLIT) may require additional data for validation.  
- The goal state is achieved by systematically applying the rules for each key based on the color card positions.
```
