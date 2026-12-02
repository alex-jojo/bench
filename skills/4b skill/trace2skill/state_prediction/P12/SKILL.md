# Complete skill directory

## File SKILL.md

---
name: p12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific rules
- **g1**: If the cell is 0, toggle itself, the cell to the right, and the cell directly below (if within bounds). If the cell is 1, toggle only the clicked cell.
- **g2**: If the cell is 0, toggle the clicked cell and all adjacent cells (orthogonal and diagonal) within bounds. If the cell is 1, toggle only the clicked cell.
- **g3**: If the cell is 0, toggle the clicked cell and its diagonal neighbors (if within bounds). If the cell is 1, toggle only the clicked cell.

### Boundary checks
- Clip effects at board edges; never access out-of-bounds cells.
- For edge cells (columns 1/3 or rows 1/3), only affect the clicked cell and its immediate horizontal/vertical neighbors (if within bounds).

### State validation
- Before applying transitions: verify the clicked cell's pre-click value (0 or 1).
- Apply all changes simultaneously using the original board state.


## Reference: Transition Rule Evidence

For detailed transition patterns, consult this reference. It specifies how each glyph affects cells based on their position and pre-click value.

- [transition-rule-evidence](references/transition-rule-evidence.md)

## File references/transition-rule-evidence.md

```markdown
## Transition Rule Evidence

### g1
- Middle cell (e.g., B): toggle self, right, and below.
- Edge cell (e.g., F): toggle only self.

### g2
- Center cell (e.g., E): toggle 3x3 grid (clip boundaries).
- Edge cell: toggle 5 cells (self + 4 neighbors).

### g3
- Center cell: toggle self and diagonals (D, F, H).
- Edge cell: toggle self and one diagonal.

All transitions use original board state.
```

