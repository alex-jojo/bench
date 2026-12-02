

## Check Cell State Before Clicking
Always verify the clicked cell's current state (0/1) before applying transitions. The transition rules depend on this value.

## Apply Glyph-Specific Transitions
For each glyph, determine how clicking a 0 or 1 affects neighboring cells. Update the board using the original state for all changes.

Apply all cell changes simultaneously using the original board state as the reference.

## Track Click Budget and Progress
Monitor remaining clicks and prioritize moves that maximize progress toward the goal while preserving click budget.
