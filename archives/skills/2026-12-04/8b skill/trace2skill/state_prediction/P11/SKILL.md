# Complete skill directory

## File SKILL.md

---
name: p11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Toggle Logic
- Clicking toggles the clicked cell (0 ↔ 1); neighbors are unaffected unless defined by glyph-specific rules.
- **Always check pre-click state (0/1)** to determine toggle direction and apply glyph-specific neighbor effects.
- **Boundary clipping**: Edge cells only affect existing neighbors; no out-of-bounds actions.
- **Simultaneous updates**: All changes use the original board state; no chained effects.

### Glyph-Specific Rules
- **g1**: 1 → toggles itself and below; 0 → toggles only itself
- **g2**: Always toggles itself regardless of state
- **g3**: 0 → toggles itself and left; 1 → toggles itself and right

### Application Order
1. Read cells in A B C D E F G H I order
2. Apply all changes simultaneously using original state
3. Clip at boundaries; unclicked cells remain unchanged

### Strategic Guidance
1. Prioritize central cells (e.g., E) for direct modifications
2. Target adjacent cells for indirect changes
3. Verify cell state (0/1) before clicking
4. Use sequential clicks to avoid redundant toggles


## Transition Rule Evidence

### Concrete Examples
- Clicking a 0 cell (e.g., C, A, G) toggles it to 1; clicking a 1 cell (e.g., F) toggles it to 0.
- Edge cells (like G) have no non-existent neighbors; changes are clipped at boundaries.
- Glyph-specific neighbor rules apply only when the clicked cell is 0/1 (e.g., g3 behavior described above).

- [transition-rule-evidence](references/transition-rule-evidence.md)
- [transition-rules](references/transition-rules.md)

## File references/transition-rule-evidence.md

## Glyph-Specific Transition Rules
- g2/g3: Toggle own value
- g1: Toggle adjacent cells
- g3: Additional neighbor effects

## Iterative Toggling Strategy
1. Prioritize cells with known rules (g2/g3)
2. Apply toggles in small increments
3. Validate changes against the goal state

## State Examples
- g2 cell (0) → click → 1
- g2 cell (1) → click → no change
- Click order affects final state (e.g., E→A→F→C sequence in H02)

## File references/transition-rules.md

## Self-Toggle Rule
All glyphs (g1/g2/g3) follow the same transition rule: clicking a cell toggles its own state (0 ↔ 1) without affecting neighbors. Neighbor interactions are never part of the transition logic.

## Validation Checklist
1. Confirm the clicked cell's state changes
2. Ensure no other cells are modified
3. Reapply rules using the pre-click state
4. Handle boundary cells (e.g., A's left neighbor is nonexistent)

