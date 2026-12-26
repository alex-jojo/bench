# Complete skill directory

## File SKILL.md

---
name: p03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-Specific Transition Rules
- **g1**: Clicking toggles:
  - Only itself if 0
  - Adjacent cells (right, below, and diagonals) if 1
- **g2**: Clicking toggles:
  - Itself and left neighbor if 1
  - Itself and below cell if 0
  - Adjacent cells (up, left, down) if 1
- **g3**: Clicking toggles itself regardless of state

### Key Strategies
- Target mismatched cells for direct progress
- Prioritize central cells (D, E, G) for propagation
- Use systematic toggling and incremental adjustments

### Technical Rules
- Read cells in A B C D E F G H I order
- Apply changes simultaneously using original state
- Clip boundaries; no chained effects
- Check clicked cell's value (0/1) before transitions

For detailed rules, see [transition-rules.md](references/transition-rules.md).


## File references/transition-rules.md

---
title: Transition Rules
description: Unified guidelines for glyph behavior and state-dependent transitions

## Glyph Behavior
- **g1 (0)**: Toggles self
- **g1 (1)**: Toggles self, right, below, and diagonals
- **g2 (0)**: Toggles self and below
- **g2 (1)**: Toggles self, left, and diagonals
- **g3**: Toggles self always

## General Rules
- Simultaneous updates
- Boundary clipping
- State checks before transitions

## Examples
- Clicking B (g1, 0) toggles B
- Clicking E (g3, 1) toggles E
- Clicking F (g2, 1) toggles F, E, C

