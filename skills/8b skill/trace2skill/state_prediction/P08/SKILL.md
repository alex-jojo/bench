# Complete skill directory

## File SKILL.md

---
name: p08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific behavior
- **g1**: Toggles itself when value is 0; toggles adjacent cells (up/down/left/right) when value is 1
- **g2**: Toggles itself regardless of value (0/1)
- **g3**: Toggles itself and adjacent cells when value is 0; toggles itself when value is 1

### Key procedure
1. Check target cell's current value (0/1)
2. Apply glyph-specific rules based on value
3. Simultaneously update all affected cells using pre-click state
4. Clip at boundaries; do not trigger chained clicks

### Validation checklist
1. Always check clicked cell's state (0/1) before applying rules
2. Verify g1 toggles adjacent cells when value is 1
3. Confirm g2 toggles itself unconditionally
4. Ensure g3 affects only adjacent cells when value is 0

### Toggling Protocol
1. Compare current state (A-I) with goal state
2. Identify cells needing toggle (0→1 or 1→0)
3. Click each required cell once
4. Verify state after each click

⚠️ Critical: Clicking any cell only toggles its own value (no neighbor effects). Always cross-check final state against goal.

### Strategic Toggling
1. Check original state in A B C D E F G H I order
2. Apply changes simultaneously using original board state
3. Prioritize g3 for adjacency optimization (affects two cells per click)
4. Stabilize g1 cells first to avoid intermediate state interference

### Best Practices
- Clip boundary interactions to valid cells
- Preserve every other cell unchanged per rules
- Avoid chained clicks by isolating each action's effects

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

### Transition Rule Evidence
#### g1 behavior
- Clicking g1 (value 0) toggles itself
- Clicking g1 (value 1) toggles adjacent cells (e.g., B(1) → A(0), C(1), E(1))
#### g2 behavior
- Clicking g2 (value 0) toggles itself
- Clicking g2 (value 1) toggles itself
#### g3 behavior
- Clicking g3 (value 0) toggles itself and adjacent cells
- Clicking g3 (value 1) toggles itself

