

## Critical Pre-Click Validation
Always check the target cell's current value (0 or 1) before applying any glyph-specific transition rule. The same glyph can have different effects depending on whether the cell contains 0 or 1 at the moment of clicking.

## Simultaneous State Updates
When applying transition rules, calculate all changes based on the original board state before any clicks are processed. Do not use intermediate states for subsequent calculations.

## Glyph Rule Application
For each glyph type (g1, g2, g3), define separate transition rules for when the cell is 0 and when it is 1. Apply the appropriate rule based on the pre-click state of the cell.

## Boundary Handling
When applying state changes, clip modifications at board boundaries and leave every other cell unchanged as specified in the system prompt.
