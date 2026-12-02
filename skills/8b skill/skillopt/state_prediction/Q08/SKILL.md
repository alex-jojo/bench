

## Position-Based Rearrangement
1. For each key press, first identify both cards of its inspection color
2. Determine their positions: BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (one in each half)
3. Apply the corresponding rearrangement rule: move both left, both right, or swap halves

## Action Prioritization
Prioritize keys that align with the target's required color positions. Verify if a key's action would move cards closer to the goal configuration before executing.

Use the inspection_colors map to determine which cards correspond to each key before performing actions.

Alternate between keys corresponding to different colors to systematically rearrange the queue.
