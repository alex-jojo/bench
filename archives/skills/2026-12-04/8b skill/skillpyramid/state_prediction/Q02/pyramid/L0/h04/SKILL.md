---
name: state-prediction-q02-h04
description: |
  Skill: Card Rearrangement via Color-Based Key Presses
---

```markdown
## Skill: Card Rearrangement via Color-Based Key Presses

### Supported Rules
1. **K2 (Green) - BOTH_RIGHT**: When both green cards are in positions 4–6, pressing K2 moves the left green card to position 1, and the right green card remains in its original position (e.g., step 1: `G44` moved from position 5 to 1, `G65` stayed at 5).  
2. **K3 (Red) - BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K3 moves the right red card to the left half (e.g., step 2: `R53` moved from position 6 to 5).  
3. **K1 (Blue) - SPLIT**: When blue cards are split (one in each half), pressing K1 moves the left blue card to the right half (e.g., step 3: `B60` moved from position 3 to 4).  

### Applicability
- These rules apply to the specific color-key mappings and observed configurations in the trajectory.  
- The rules are derived from the given steps where the queue changed after pressing the key.  

### Unresolved Cases
- **BOTH_LEFT**: No examples in the trajectory.  
- **SPLIT for other keys**: Not tested (e.g., K2 or K3 in SPLIT scenarios).  
- **BOTH_RIGHT for other keys**: Not tested (e.g., K1 in BOTH_RIGHT).  

### Evidence
- Trajectory `H04` shows the key presses and queue transitions, confirming the rules above.  
- The terminal reward (1) validates the success of the sequence under these rules.  
``` 

This skill captures the observed patterns in the trajectory but acknowledges limitations in generalizing to untested configurations.
