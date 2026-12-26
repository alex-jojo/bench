---
name: p03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


## Strategic Click Order

1. **Goal Alignment**: Compare the current state with the target goal to identify cells needing change.
2. **Reverse Engineering**: Work backward from the goal state to determine necessary intermediate states.
3. **Dependency Analysis**: Click cells that affect multiple target cells first (e.g., center cells in 3x3 grids).
4. **State Impact**: Consider how each click's ripple effects (if any) will influence subsequent steps.

## Glyph-Specific Transition Rules

Apply these rules based on the clicked cell's pre-click value (0 or 1) and glyph:

### g1
- **Value 0**: Toggle only the clicked cell (e.g., step 5: B 0 → 1)
- **Value 1**: Toggle the clicked cell and the cell directly to its right (if within bounds, e.g., step 1: B 1 → 0 and E 0 → 1)

### g2
- **Value 0**: Toggle only the clicked cell (observed in step 7: A 0 → 1)
- **Value 1**: No effect (no evidence exists for this case)

### g3
- **Value 0**: Toggle the clicked cell and the cell directly below (e.g., step 4: D 0 → 1 and G 1 → 0)
- **Value 1**: Toggle only the clicked cell (e.g., step 3: G 1 → 0)

## Critical Implementation Notes
1. Always check the clicked cell's pre-click value before applying rules
2. Apply changes simultaneously using the original board state
3. Clip at board boundaries (e.g., no cell to the right of column 3)
4. Do not trigger chained clicks from this action


## Proven Strategies

### Proven Strategies
- **Toggle-Based Correction**: Clicking a cell toggles its state (0 ⇄ 1) and no other cells are affected. Verify this behavior matches recorded transitions before applying changes.
- **Prioritize Goal-Divergent Cells**: First click cells whose current state contradicts the goal state. This reduces discrepancies systematically.
- **Revisit Cells When Needed**: If intermediate steps inadvertently alter a cell's state, revisit it to correct errors introduced by prior actions.
- **Repeated Clicks**: Reverse prior state changes. Critical for iterative refinement (e.g., clicking a cell twice toggles it back and forth).
- **Leverage Simultaneous Updates**: All changes apply to the original board state at once. Plan sequences without worrying about intermediate interference.