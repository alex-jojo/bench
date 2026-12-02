

## Sequential Clicking Strategy
Always click cells in a sequence that incrementally aligns the current state with the goal, considering both cell values and glyph transition rules.

## Click Budget Management
Plan clicks to ensure sufficient remaining actions for critical transformations, avoiding premature termination due to exhausted click budgets.

## Verify Goal State
Always check if current colors match goal_colors before making any click. If matched, terminate immediately with success.

Prioritize clicks that reduce the difference between current and goal states by analyzing cell value-dependent transitions.
