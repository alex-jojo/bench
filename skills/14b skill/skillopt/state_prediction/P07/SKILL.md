

## Always Check Cell Value Before Clicking
Before clicking any cell, explicitly verify its current value (0 or 1) to determine which transition rule applies for its glyph. The same glyph may behave differently based on this value.

## Apply Changes Simultaneously
When multiple clicks are planned, calculate all state changes based on the original board state before any clicks. Do not use intermediate states for subsequent calculations.

## Glyph-Specific Patterns
Recognize that same glyphs may require different click strategies based on cell value (e.g., clicking a 0 vs 1 may produce different neighbor updates).

## Prioritize Goal-Aligned Clicks
Compare the current state to the goal state. Prefer clicking cells that are currently mismatched from their goal values, especially when their value (0/1) aligns with the rule that would flip them correctly.
