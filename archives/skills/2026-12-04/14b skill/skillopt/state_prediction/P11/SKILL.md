

## Critical Pre-Click Validation
Always check the current value (0 or 1) of the target cell before applying any glyph-specific transition rule. The same glyph may have different effects depending on whether the cell is 0 or 1.

## Simultaneous State Updates
When applying multiple clicks, always compute all changes based on the original board state before applying any modifications. Do not use intermediate states for subsequent calculations.

## Rule Independence Principle
Transition rules for glyphs must be applied independently of the goal state and remaining click budget. Focus solely on the current cell value and original board configuration when executing rules.

## Glyph-Based Transition Rules
Buttons with the same glyph (e.g., g1, g2, g3) share a transition rule. Always group clicks by glyph type when determining effects on the board state.
