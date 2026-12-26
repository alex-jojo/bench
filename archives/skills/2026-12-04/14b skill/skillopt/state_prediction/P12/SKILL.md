

## Critical Rule: Value-Dependent Transitions
Always check the clicked cell's current value (0 or 1) before applying its glyph's transition rule. The same glyph may have different effects based on whether the cell is 0 or 1.

## Critical Rule: Original State Consistency
When applying multiple changes, always use the original board state from the beginning of the turn, not intermediate updates. All changes must be calculated simultaneously based on the initial state.

## Glyph-Specific Behavior
Each glyph (g1, g2, g3) has distinct transition rules that depend on the clicked cell's value. For example, clicking a g1 cell with value 0 may flip adjacent cells differently than clicking the same glyph with value 1.

## Critical Rule: Avoid Chained Effects
Each click's effect must be calculated independently. Do not assume that clicking one cell will influence another cell's state before all changes are applied simultaneously.
