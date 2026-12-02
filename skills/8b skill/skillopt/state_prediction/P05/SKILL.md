

## Check Cell State Before Clicking
Always verify if a cell is 0 or 1 before clicking, as this affects neighboring cell transitions differently for identical glyphs.

## Glyph-State Prioritization
Check both the glyph and pre-click cell value (0/1) for all buttons. Same-glyph transitions vary based on pre-click state, so prioritize glyphs with predictable effects.

## Simultaneous State Updates
Apply all changes based on the original board state to prevent chained effects and ensure accurate, board-wide transformations.

## Click Impact Evaluation
Always simulate the effect of a click on the current state before executing it. Calculate how many cells would match the goal_colors after applying the transition rule.
