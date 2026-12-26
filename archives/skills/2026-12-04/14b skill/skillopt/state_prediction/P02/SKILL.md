

## Core Transition Rules
Always check the current value (0 or 1) of the clicked cell before applying the transition rule, as the effect depends on this value.

## Simultaneity Requirement
Apply all changes simultaneously based on the original board state, not the updated state after each click, to avoid chained effects.

## Glyph-Specific Handling
Treat each glyph's transition rule independently, and determine the effect based on the cell's current state (0 or 1) before the click.

Avoid triggering chained clicks - each click should be an independent action based on the current state.
