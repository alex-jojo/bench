# Complete skill directory

## File SKILL.md

---
name: q07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

Refer to [transition-rules.md](references/transition-rules.md) for exact position swaps. Always verify branch classification before applying rules.

### Key-Specific Rearrangement Rules

Apply these deterministic rules based on key, branch, and color:

- **K1 (Blue)**
  - **BOTH_LEFT**: Swap positions 1↔2, leave 3-6 unchanged
  - **BOTH_RIGHT**: Swap positions 5↔6, leave 1-4 unchanged
  - **SPLIT**: Swap positions 3↔4, leave others unchanged

- **K2 (Red)**
  - **BOTH_LEFT**: Swap positions 1↔3, leave 2,4-6 unchanged
  - **BOTH_RIGHT**: Swap positions 5↔6, leave 1-4 unchanged
  - **SPLIT**: Swap positions 2↔5, leave others unchanged

- **K3 (Green)**
  - **BOTH_LEFT**: Swap positions 2↔3, leave 1,4-6 unchanged
  - **BOTH_RIGHT**: Swap positions 4↔6, leave 1-3 unchanged
  - **SPLIT**: Swap positions 1↔6, leave others unchanged

**Critical Constraints**:
1. Only the inspected color's cards are moved during rearrangement.
2. For SPLIT cases, swap between halves (e.g., pos 1↔4, 2↔5, 3↔6) unless otherwise specified.
3. K2 (Red) SPLIT: Move front red card to position 3 and back red card to position 1.
4. K3 (Green) SPLIT: Ensure green cards align in positions 1 and 3 before applying actions.
5. K1/BOTH_RIGHT: Example - [B31, B42] in positions 4-5 becomes [B42, B31].
6. K2/BOTH_RIGHT: Move both R cards to front (e.g., positions 5-6 → 4-5, shifting others right).
7. K3/BOTH_LEFT: Rotate left three positions rightward (e.g., [R19, G34, G82] → [G34, G82, R19]).

## Validation Checklist
1. Identify both target color cards before acting
2. Confirm branch type (BOTH_LEFT/BOTH_RIGHT/SPLIT)
3. Apply only the cards specified in the rule table
4. Never involve non-target cards in swaps


## File references/transition-rules.md

---
name: transition-rules
description: Key-specific rearrangement rules for each branch case
---

## Key Branch Rules

### K1 (B - Blue)
- **BOTH_RIGHT**: Swap cards in positions 4 and 6 with positions 2 and 5 (e.g., B32@4 ↔ R97@2 and B69@6 ↔ G25@5)
- **BOTH_LEFT**: Swap cards in positions 1 and 3 with positions 6 and 4 (e.g., R97@2 ↔ B32@6 and R7@3 ↔ G84@4)
- **SPLIT**: Swap middle-right (position 3) with back-left (position 6)

### K2 (R - Red)
- **BOTH_LEFT**: Swap cards in positions 2 and 3 with positions 1 and 6 (e.g., R97@2 ↔ B32@1 and R7@3 ↔ B69@6)
- **BOTH_RIGHT**: Swap cards in positions 4 and 6 with positions 3 and 5 (e.g., R97@4 ↔ R7@3 and G25@5 ↔ B69@6)
- **SPLIT**: Swap front-right (position 2) with middle-left (position 3)

### K3 (G - Green)
- **BOTH_LEFT**: Swap cards in positions 1 and 3 with positions 5 and 4 (e.g., G84@1 ↔ G25@5 and R7@3 ↔ R97@4)
- **BOTH_RIGHT**: Swap cards in positions 4 and 6 with positions 2 and 1 (e.g., G25@4 ↔ B32@2 and G84@6 ↔ B69@1)
- **SPLIT**: Swap middle-right (position 3) with back-left (position 6)

