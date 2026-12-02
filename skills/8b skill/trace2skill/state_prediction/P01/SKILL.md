# Complete skill directory

## File SKILL.md

---
name: p01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific behavior
- **g1 (A, H, I)**: Toggle itself regardless of state
- **g2 (E, F, G)**: Toggle self if 0; toggle self + adjacent cells if 1
- **g3 (B, C, D)**: Toggle self if 0; toggle self + left neighbor if 1

### Execution Protocol
1. Read cells in A B C D E F G H I order
2. Record original state of clicked cell
3. Apply all changes based on original state simultaneously
4. Clip boundaries, skip unchanged cells

### Key Transition Rules
- Always verify clicked cell's pre-action value (0/1)
- Adjacent influence varies by glyph/state (e.g., g3 affects left neighbor when value is 1)
- Edge cells only affect valid neighbors

See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed patterns and examples.


## Validation Checkpoints

### Post-Click Verification
1. Compare clicked cell's pre-click state (0/1) with glyph rules
2. Confirm neighbor changes match transition logic
3. Prioritize goal-critical cells

### Iterative Refinement
1. Identify cells with highest discrepancy from goal
2. Apply changes one cell at a time
3. Re-evaluate after each click

## File references/transition-rule-evidence.md

## Transition Rule Evidence

### Glyph Rule Examples
- **g1 (0)**: Toggles itself
- **g1 (1)**: Toggles itself + right neighbor
- **g2 (0)**: Toggles itself
- **g2 (1)**: Toggles itself + adjacent cells
- **g3 (0)**: Toggles itself
- **g3 (1)**: Toggles itself + left neighbor

### Boundary Cases
- Corner cells (A, C, G, I): 2 neighbors
- Edge cells (B, D, H): 3 neighbors

### Verification Steps
1. Read cells in A B C D E F G H I order
2. Apply changes using original state
3. Clip boundaries, preserve unchanged cells

