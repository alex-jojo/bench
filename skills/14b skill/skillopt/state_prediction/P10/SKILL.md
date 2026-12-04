

## State-Dependent Rule Application
For any button click: 1) Verify the cell's current state (0/1) 2) Apply the glyph's rule corresponding to that state 3) Remember that rules for the same glyph differ based on the cell's value at time of click.

## Simultaneous State Application
When performing multiple clicks, always base all transitions on the original board state from before any clicks in the current step. Do not use intermediate state changes within the same step for subsequent clicks.

## Goal-Oriented Click Sequencing
Systematically select cells to click based on their glyph type and current value, prioritizing those that will most directly contribute to achieving the target goal state.

## Iterative Adjustment
Use repeated clicks on the same button position when needed to gradually adjust neighboring cells toward the target configuration. This is especially effective for glyphs with state-dependent rules.
