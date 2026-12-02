

## Pre-Click Validation
Always check the target cell's current value (0 or 1) before applying any glyph-specific transition rules, as the same glyph can behave differently based on this value.

## Simultaneous Update Protocol
When applying multiple changes, always use the original board state from before any clicks in the current step. Ignore intermediate updates to prevent cascading errors and apply all changes simultaneously.

## Glyph Grouping
Group actions by glyph type since buttons with the same glyph share transition rules. Prioritize clicking buttons with identical glyphs to apply consistent transformation logic.

## Resource Management
Use the click budget efficiently by avoiding redundant actions and ensuring each click contributes to achieving the goal state.
