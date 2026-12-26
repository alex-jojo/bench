

## Glyph-Specific Transition Rules
Always apply the transition rule associated with a button's glyph (g1/g2/g3), which may behave differently based on the clicked cell's current value (0 or 1).

## Iterative Adjustment
Use multiple clicks to incrementally modify the board state, as single clicks rarely achieve the goal directly.

## Critical Pre-Click Validation
Always check the target cell's current value (0 or 1) before clicking. The same glyph may have different transition effects depending on whether the cell is 0 or 1.

## Simultaneous Transition Handling
When applying changes, use the original board state before any clicks in the current step. All transitions must be calculated simultaneously based on the original state, not intermediate updates.
