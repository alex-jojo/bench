

## Simultaneous State Updates
When applying multiple clicks, use the original board state for all transitions. Calculate all changes based on pre-click values, then apply them simultaneously.

## Check Cell State Before Clicking
Always verify the clicked cell's current value (0/1) and glyph type before applying transitions. Different glyphs have distinct 0/1 behavior rules.

## Glyph-based Transition Strategy
When clicking buttons, prioritize glyphs with transition rules that affect neighboring cells. Check the cell's state (0/1) before clicking to predict outcomes.

## Prioritize High-Impact Clicks
Evaluate which clicks will most reduce the Hamming distance to the goal state. Focus on cells that flip the most differing bits between current and target states while respecting cell-state-dependent transition rules.
