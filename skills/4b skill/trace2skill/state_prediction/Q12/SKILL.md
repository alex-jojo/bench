---
name: q12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

When pressing a key:
1. Identify the two cards of the inspected color (e.g., B for K1)
2. Determine their positions: BOTH_LEFT (positions 1-3), BOTH_RIGHT (4-6), or SPLIT
3. Apply the rule: swap cards in BOTH_LEFT/BOTH_RIGHT, or move left card to front (1) and right card to fourth position (4) in SPLIT
4. Ensure no other cards are moved

### Color-specific transition rules
- **K1 (B):**
  - BOTH_LEFT: Swap B cards in positions 1-3 (e.g., 1↔2, 2↔3)
  - BOTH_RIGHT: Swap B cards in positions 4-6 (e.g., 4↔5, 5↔6)
  - SPLIT: Swap B cards between halves (e.g., 4↔1, 5↔4)

- **K2 (G):**
  - BOTH_LEFT: Swap G cards in positions 1-3
  - BOTH_RIGHT: Swap G cards in positions 4-6
  - SPLIT: Swap G cards between halves

- **K3 (R):**
  - BOTH_LEFT: Swap R cards in positions 1-3
  - BOTH_RIGHT: Swap R cards in positions 4-6
  - SPLIT: Swap R cards between halves

### Branch validation
After each action, verify:
1. SPLIT: Cards are swapped between first/second halves
2. BOTH_LEFT/BOTH_RIGHT: Both cards remain in their designated half
3. No card moves outside 1-6

### Premature Movement Warning
Only move cards when explicitly required by the rule. Avoid unnecessary shifts that disrupt goal progression.

### Proven transitions
- **K1 (B) with SPLIT**: Swap B cards in split positions (e.g., 4↔1, 5↔4)
- **K3 (R) with BOTH_LEFT**: Swap R cards in positions 1-2 with position 3
- **K2 (G) with BOTH_RIGHT**: Swap G cards in positions 5-6 with position 4
