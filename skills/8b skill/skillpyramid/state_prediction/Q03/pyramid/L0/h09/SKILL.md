---
name: state-prediction-q03-h09
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q03
---

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q03

## Supported Rules
1. **K1 (G)**:
   - **BOTH_LEFT**: Moves both G cards to the right half (positions 4-6), shifting them right by one position.  
     *Example*: Initial G cards at positions 2 and 3 → after K1 press, they are at positions 3 and 4 (split).
   - **SPLIT**: Swaps the left and right G cards.  
     *Example*: If G cards are in split positions, they are swapped to the opposite half.

2. **K2 (R)**:
   - **SPLIT**: Moves the right R card to the left half (positions 1-3), while the left R card remains.  
     *Example*: R cards at positions 2 (left) and 5 (right) → after K2 press, R cards are at positions 2 and 3 (split).
   - **BOTH_LEFT**: Moves both R cards to the right half (positions 4-6), shifting them right by one position.  
     *Example*: R cards at positions 2 and 3 (left) → after K2 press, they are at positions 3 and 4 (split).

3. **K3 (B)**:
   - **SPLIT**: Swaps the left and right B cards, moving the left B to the right half and the right B to the left half.  
     *Example*: B cards at positions 1 (left) and 6 (right) → after K3 press, B cards are at positions 5 (left) and 6 (right).
   - **BOTH_RIGHT**: No change (untested).  
     *Example*: B cards at positions 5 and 6 (right) → after K3 press, they remain in positions 5 and 6 (untested).

## Unresolved Cases
- **K3 (B) BOTH_RIGHT**: The rule for both B cards in the right half is unclear. Step 3 shows no change, but step 6 suggests a potential split. Further evidence is needed.
- **K1 (G) BOTH_RIGHT**: No observed case, so rules for this scenario remain untested.
- **K2 (R) BOTH_RIGHT**: No observed case, so rules for this scenario remain untested.

## Observations
- The trajectory shows that K1, K2, and K3 have distinct rearrangement patterns based on the position of their respective colors.
- The goal state was achieved in step 5 (after K2 press), but the reward was 0 due to budget exhaustion.
- All rules are inferred from observed transitions and must be validated with additional data.
```
