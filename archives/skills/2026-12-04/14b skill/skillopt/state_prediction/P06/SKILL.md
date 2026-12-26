

## Critical Rule: Value-Dependent Glyph Application
Always check the current cell's value (0 or 1) before applying its glyph's transition rule. The same glyph may behave differently based on this value.

## Critical Rule: Simultaneous State Updates
Apply all changes simultaneously using the original board state from before the click, not intermediate updates. This prevents cascading errors from partial state changes.

## Critical Rule: Goal-Oriented Click Selection
Prioritize clicking cells that differ from the goal state. Focus on cells where your action can directly reduce the difference between current and target states.

## Critical Rule: Avoid Redundant Clicks
Evaluate whether a click will have any effect on the board state. Avoid clicking cells that are already in their target state unless required by glyph rules.
