# Complete skill directory

## File SKILL.md

---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-specific transition rules
- **K1 (R):**
  - BOTH_LEFT: Move leftmost R to end
  - BOTH_RIGHT: Swap cards in-place (pos4 ↔ pos6) to align with target positions 3-4
  - SPLIT: Move rightmost R to front

- **K2 (B):**
  - BOTH_LEFT: Move rightmost B to end
  - BOTH_RIGHT: Move leftmost B to front
  - SPLIT: Swap split B cards (e.g., pos3 ↔ pos4)

- **K3 (G):**
  - BOTH_LEFT: Swap cards directly (pos1 ↔ pos3) to preserve order
  - BOTH_RIGHT: Swap cards in-place (pos4 ↔ pos6)
  - SPLIT: Move rightmost G to front

### Validation checklist
1. Verify color distribution (BOTH_LEFT/RIGHT/SPLIT) via queue inspection.
2. Confirm exact positions (e.g., BOTH_LEFT = 1-3, SPLIT = one in each half).
3. Track movement direction (e.g., move rightmost card to front for SPLIT).
4. Document unresolved effects (e.g., card overlaps) as exceptions.

### Pre-Action Steps
- Cross-check inspected color positions with target state.
- Ensure actions contribute to final configuration (e.g., aligning B67 before B38 for blue cards).

- [split-case-handling](references/split-case-handling.md)

- [split-case-rules](references/split-case-rules.md)

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/split-case-handling.md

## Split Case Handling

### Key Principles
- **Always check target positions** before acting.
- **Move cards toward goals**: In split cases, move the card closer to its target half (e.g., move second-half card to end if target is in second half).
- **Avoid swaps** unless rule tables require them.

### Example
If B59 is in position 3 and B33 in 5 (split), and B33's target is position 4, move B33 to 6 to align with the goal.

## File references/split-case-rules.md

## SPLIT Case Rules
### K1 (Red)
- Move rightmost R card to front. Example: R20 at 1 and R49 at 4 → move R49 to front.
### K2 (Blue)
- Swap split B cards. Example: B75 at 3 and B32 at 6 → swap B75 and B32.
### K3 (Green)
- Move rightmost G card to front. Example: G54 at 3 and G84 at 4 → move G84 to front.

## File references/transition-rule-evidence.md

## Transition Rule Evidence

### K1 (R) Both_Right Fix
Swapping R cards in positions 4-6 (e.g., pos4 ↔ pos6) achieves target configuration (positions 3-4).

### K3 (G) Split Fix
Split cases (e.g., positions 3 and 4) require swapping cards directly, not moving to end. Example: G54 (pos3) ↔ G84 (pos4) aligns with recorded success.

### Both_Left Order Preservation
Swapping cards in first half (e.g., pos1 ↔ pos3) maintains relative order, avoiding structural disruptions.

