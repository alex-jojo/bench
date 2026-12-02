

## Position Analysis
1. For each key's color, scan the queue to find both cards of that color
2. Determine if both cards are in positions 1-3 (BOTH_LEFT), 4-6 (BOTH_RIGHT), or split between halves (SPLIT)
3. Verify position state before selecting a key
4. Use this classification to guide rearrangement and prioritize keys whose colors appear in the goal's first three positions first

## Action Selection
- BOTH_LEFT: Move both cards to the leftmost available positions
- BOTH_RIGHT: Move both cards to the rightmost available positions
- SPLIT: Swap cards between left and right halves while maintaining relative order

## Action Effectiveness Check
After each press, verify if the queue is moving closer to the goal. If no progress is made, switch to a different key strategy.

## Iterate until target achieved
Continue applying key actions incrementally until the queue matches the target configuration, even if intermediate steps seem to have no effect.
