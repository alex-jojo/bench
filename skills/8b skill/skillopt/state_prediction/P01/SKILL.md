

## Click Prioritization
Prioritize clicks that reduce the number of differing cells between current state and goal. Before clicking, evaluate how the move affects the goal state difference. Prioritize actions that reduce this difference most significantly. Simulate each click's effect using the original board state to avoid unintended consequences.

## Budget Management
Track remaining clicks strictly. If less than 3 clicks remain, perform exhaustive state analysis before next action. Reserve at least one click for final adjustments if remaining clicks are fewer than differing cells. Avoid redundant moves. If budget is low, focus on critical transformations that directly match goal patterns.

## Glyph-State Interaction
Always verify the target cell's state (0/1) before clicking to apply the correct transition rule for its glyph type. Same glyphs may behave differently based on their current state.

## Simultaneous State Application
Apply all changes based on the original board state from before the click. Execute transitions using the pre-click state to ensure correct simultaneous updates across the grid.
