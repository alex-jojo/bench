---
name: state-prediction-q11-h20
description: |
  Skill: Rearrangement Rules for Key Presses
---

```markdown
## Skill: Rearrangement Rules for Key Presses

### Supported Rules
1. **K2 (Green)**:
   - **BOTH_RIGHT**: Move both green cards to the left half, preserving their order. 
     - Example: If green cards are in positions 4 and 5, they move to positions 3 and 4.
2. **K3 (Blue)**:
   - **BOTH_LEFT**: Move the first blue card to the right half, keeping the second in place.
     - Example: If blue cards are in positions 1 and 2, the first (position 1) moves to position 4, and the second (position 2) stays.
   - **BOTH_RIGHT**: No observed effect in the provided trajectory. Further testing is required.
3. **K1 (Red)**:
   - **BOTH_RIGHT**: Move the first red card to the left half, keeping the second in place.
     - Example: If red cards are in positions 5 and 6, the first (position 5) moves to position 2, and the second (position 6) stays.

### Applicability
- **K2** and **K1** rules are validated by steps 1 and 3, respectively.
- **K3**'s **BOTH_LEFT** rule is validated by step 2. Its **BOTH_RIGHT** behavior remains untested in the provided data.

### Unresolved Cases
- **K3** when both cards are in the right half (BOTH_RIGHT): The trajectory shows no change in step 4, but this could be due to the goal state being reached, not a rule. Further evidence is needed to confirm the rule.

### Observations
- The rules are consistent with the given trajectory, achieving the goal within the budget. Untested scenarios may require additional data.
```
