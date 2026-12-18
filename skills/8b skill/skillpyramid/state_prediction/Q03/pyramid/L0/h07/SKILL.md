---
name: state-prediction-q03-h07
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules

**K1 (G):**
- **BOTH_LEFT**: Move the two G cards to positions 3 and 4 (left half).  
  *Example:* Trajectory H07, Step 4: G cards in positions 2 and 3 (left) → moved to 3 and 4.
- **BOTH_RIGHT**: Move the two G cards to positions 3 and 4 (left half).  
  *Example:* Trajectory H07, Step 1: G cards in positions 4 and 5 (right) → moved to 3 and 4.
- **SPLIT**: Move the left G card to position 1, leaving the right G card in its original position.  
  *Example:* Trajectory H07, Step 5: G cards in positions 3 and 4 (split) → left G (position 3) moved to 1.

**K2 (R):**
- **BOTH_RIGHT**: Move the rightmost R card to position 2 (left half).  
  *Example:* Trajectory H07, Step 2: R cards in positions 5 and 6 (right) → right R (position 6) moved to 2.
- **SPLIT**: Move the left R card to position 3 (left half).  
  *Example:* Trajectory H07, Step 6: R cards in positions 2 and 5 (split) → left R (position 2) moved to 3.
- **BOTH_LEFT** (untested): Likely move the left R card to position 5 (right half).  
  *Note:* No explicit test case exists for this scenario.

**K3 (B):**
- **SPLIT**: Swap the two B cards.  
  *Example:* Trajectory H07, Step 3: B cards in positions 1 and 6 (split) → swapped to positions 5 and 6.
- **BOTH_LEFT/BOTH_RIGHT** (untested): Likely swap cards to opposite halves.  
  *Note:* No explicit test case exists for this scenario.

### Unresolved Cases
- **K2 BOTH_LEFT**: Rule not tested; speculative behavior may involve moving the left R to the right half.
- **K1 SPLIT**: Only tested case involves left G moving to position 1; no evidence for other split configurations.
- **K3 BOTH_LEFT/BOTH_RIGHT**: No data to confirm rules for same-half scenarios.

### Observations
- All tested cases align with the described rules, achieving the goal in 6 steps (reward 1).  
- Key actions consistently manipulate card positions based on color and split/alignment states.  
- Untested cases require further validation but follow logical patterns inferred from existing data.
```
