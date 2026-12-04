# Complete skill directory

## File SKILL.md

---
name: p04-next-state
description: Predict the complete state after one action.
---

## Transition rules

## Transition rules

Apply glyph-specific rules observed in success records:
- **g1**: Clicking a 0 sets the cell to 1. Clicking a 1 toggles only the clicked cell (0→1 or 1→0).
- **g2**: Clicking a 0 sets the cell to 1. Clicking a 1 toggles the clicked cell and its left neighbor (clip at left boundary).
- **g3**: Clicking a 0 sets the cell to 1 and its left neighbor to 0. Clicking a 1 sets the cell and both neighbors to 0 (clip at boundaries).

### Validation Checklist
1. Verify the clicked cell's pre-state (0/1) before applying rules
2. Apply changes simultaneously using original board state
3. Clip at boundaries, leave other cells unchanged
4. Cross-reference with failure memories (e.g., H03 steps 1-7)

### Boundary Handling
- For leftmost cells (A, D, G), no left neighbor exists
- For rightmost cells (C, F, I), no right neighbor exists
- Changes stop at grid edges

### Exploration Strategy
Prioritize clicking g3 buttons when they are 1 to complete their transition rule. With limited clicks, focus on glyphs with incomplete data (e.g., g3) before testing edge cases for known rules.

### Unknown Glyphs
When a glyph's rule is unknown, test it by clicking an instance and observing effects on the clicked cell and neighbors. Document the rule explicitly and apply it to all instances of that glyph.

- See [detailed glyph rules](references/transition-rules.md) for explicit toggle behavior


## File references/transition-rules.md

---
name: transition-rules
description: Detailed toggle behavior for each glyph
---

## Glyph Transition Rules

### g1
- **Behavior**: Clicking 0 → set to 1. Clicking 1 → toggle self (0↔1)
- **Example**: Clicking G (g1) changes G from 0→1. Clicking I (g1) changes I from 1→0.
- **Condition**: Applies regardless of cell state

### g2
- **Behavior**: Clicking 0 → set to 1. Clicking 1 → toggle self and left neighbor (clip at left boundary)
- **Example**: Clicking B (g2) when B=1 toggles B and A. Clicking H (g2) when H=0 sets H to 1.
- **Condition**: Applies based on clicked cell's pre-state

### g3
- **Behavior**: Clicking 0 → set self to 1 and left neighbor to 0. Clicking 1 → set self and both neighbors to 0 (clip at boundaries)
- **Example**: Clicking E (g3) when E=0 toggles E and D. Clicking C (g3) when C=1 toggles C, B, and D.
- **Condition**: Applies based on clicked cell's pre-state

