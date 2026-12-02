

## Simultaneous State Updates
When applying changes from a click, use the original board state before any clicks in the current step. All changes must be calculated simultaneously based on the pre-click state, not intermediate updates.

## Glyph Rule Application
Always check the cell's current value (0 or 1) before clicking. The same glyph may have different effects depending on whether the cell contains 0 or 1 at the moment of clicking.

## Rule Application Discipline
When applying a transition rule for a glyph, use the cell's pre-click value (0/1) to determine which variant of the rule to execute. Do not assume the cell's state will remain consistent across clicks.

## Systematic Exploration
Process cells in the order specified by `state_order` (A to I) to ensure comprehensive coverage of the board, revisiting cells as needed based on state changes.
