# Complete skill directory

## File SKILL.md

---
name: p07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific transition rules
- **g1**: Toggle the clicked cell (0→1 or 1→0) regardless of value. No neighbor effects.
- **g2**: 
  - If value is 0: Toggle cell to 1 and right neighbor to 0
  - If value is 1: Toggle cell to 0 and right neighbor to 1
- **g3**: 
  - If value is 0: No effect
  - If value is 1: Toggle cell to 0 with no neighbor changes

### Critical workflow
1. Read state in ABCDEFGHI order using original values
2. Apply glyph-specific rules based on clicked cell's original value
3. Clip boundary effects and apply all changes simultaneously
4. Never assume neighbor interactions; always verify original state

### Additional strategies
- **Critical Cell Prioritization**: Click cells directly in the target pattern to align states. Example: Toggle C (g1) twice to reverse state.
- **Edge/Corner Prioritization**: Click B, D, G, H first to minimize neighbor interference.
- **Boundary Handling**: Use g1/g2 on edges (A/H/G/I) to avoid unintended neighbor changes.

- [transition-rule-evidence](references/transition-rule-evidence.md)### See [transition-rule-evidence](#transition-rule-evidence) for detailed examples and mechanics.


## File references/transition-rule-evidence.md

## Transition Rule Examples
### g2 0-state click
- Clicking H (g2, 0) → H becomes 1, I becomes 0
- Clicking A (g2, 0) → A becomes 1, B becomes 0
### g3 1-state click
- Clicking B (g3, 1) → B becomes 0
- Clicking E (g3, 1) → E becomes 0
### Boundary cases
- Clicking I (rightmost cell) only affects itself
- Clicking A (top-left) only affects itself and B

