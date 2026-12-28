---
name: state-prediction-q02-h11
description: |
  Skill: Key Press Rearrangement Rules
---

```markdown
### Skill: Key Press Rearrangement Rules

**Supported Rules:**
- **K1 (B)**: When both blue cards are in the second half (BOTH_RIGHT), swap the two blue cards with the cards in positions 3 and 5.  
  - **Example**: Initial positions 4 (B38) and 6 (B10) → After swap, B38 moves to 3, B10 to 5, and G76 (position 5) moves to 4, G26 (position 3) moves to 6.

- **K2 (G)**: When both green cards are in the second half (BOTH_RIGHT), move the green card from position 4 to 5.  
  - **Example**: Initial positions 4 (G76) and 6 (G26) → After press, G76 moves to 5, G26 remains at 6.

- **K3 (R)**: When both red cards are in the first half (BOTH_LEFT), swap the two red cards with the cards in positions 1 and 3.  
  - **Example**: Initial positions 1 (R17) and 2 (R88) → After swap, R88 moves to 1, R17 to 3, and B38 (position 3) moves to 2.

**Unresolved Cases:**
- **SPLIT** (one card in each half): No evidence from trajectories to determine rules for this case.
- **Other positions**: Rules for keys when cards are in non-both-left/right scenarios (e.g., one card in first half, one in second) are not tested and cannot be inferred.

**Evidence:**
- **Trajectory H11** confirms the rules for K1 (B), K2 (G), and K3 (R) in their respective cases.  
- **Terminal reward 0** indicates the goal was not reached within the budget, but individual steps (e.g., K1, K3 presses) align with the derived rules.  
- **Failed episodes** (e.g., H11) include correct steps, supporting the consistency of the rules.

**Conclusion:**
The rules for K1, K2, and K3 are supported by the provided trajectories. Unresolved cases (e.g., SPLIT) require further testing. The rules are applicable only when the cards are in the specified positions (BOTH_LEFT, BOTH_RIGHT) for each key.  
```
