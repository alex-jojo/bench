---
name: state-prediction-q06-h01
description: |
  Skill: Rearrangement Rules for Keys K1, K2, and K3
---

```markdown
## Skill: Rearrangement Rules for Keys K1, K2, and K3

### Supported Rules
1. **Key K2 (B)**:
   - **BOTH_RIGHT**: When both B cards are in positions 4–6, pressing K2 moves them to positions 2–3 (left half), swapping with the first two cards.  
     *Example*: Initial state: `["G41","R42","B16","B41","G64","R98"]` → After K2: `["R42","B16","B41","G64","R98","G41"]`.
   - **SPLIT**: When one B card is in the left half (1–3) and one in the right (4–6), pressing K2 moves the left B card to position 2 and the right B card to position 4.  
     *Example*: Before: `["B41","R42","B16","G64","R98","G41"]` → After K2: `["G64","B16","R42","B41","R98","G41"]` (assuming corrected typo).

2. **Key K1 (G)**:
   - **SPLIT**: When one G card is in the left half (1–3) and one in the right (4–6), pressing K1 moves the right G card to position 4, swapping with the card at position 4.  
     *Example*: Before: `["R42","B16","B41","G64","R98","G41"]` → After K1: `["B41","R42","B16","G64","R98","G41"]` (G41 remains at position 6, but G64 stays at position 4).

### Unresolved Cases
- **K1 (G) BOTH_RIGHT**: Not observed in the trajectory. Pressing K1 when both G cards are in the right half (positions 4–6) may leave them unchanged or swap them with other cards, but no evidence is provided.
- **K3 (R)**: No steps involving K3 are recorded in the trajectory, so its rules remain undetermined.

### Observations
- The terminal reward (1) is achieved in step 4, confirming the goal state `["G64","B41","R42","G41","R98","B16"]` is reached within the budget.
- The trajectory demonstrates that key actions can alter card positions based on their initial placement (BOTH_LEFT, BOTH_RIGHT, SPLIT), but some rules (e.g., K1 BOTH_RIGHT) require further testing.
```
