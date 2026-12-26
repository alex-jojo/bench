# Color-Driven Rearrangement Based on Key and Card Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) with SPLIT case by applying color-based rearrangement rules based on positional cases.

## Possible Strategies
1. Identify both instances of the target color (G) in the current queue.
2. Determine the positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on their locations.
3. Apply the rearrangement rule for the given case (SPLIT for G).
4. Simulate the key press effect on the queue.

## Retrieved Lessons
- **K1 (G) - SPLIT**: Swap the G cards with the first and fifth elements in the queue (as observed in trajectory H17).
- **Key Press Cost**: Every key press (even if the queue remains unchanged) costs one action.
- **Positional Case Rules**: The same key and case always use the same rearrangement rule.

## Execution Checklist
1. **Identify G cards**: Locate both G cards in the current queue. In the initial queue, G81 (position 2) and G83 (position 4).
2. **Determine case**: Since one G is in the first half (position 2) and the other in the second half (position 4), the case is SPLIT.
3. **Apply SPLIT rule**: Swap the first G (position 2) with the first element (R90) and the second G (position 4) with the fifth element (R53).
4. **Simulate queue**: After swapping, the queue becomes:
   - Position 1: G81
   - Position 2: R90
   - Position 3: B46
   - Position 4: R53
   - Position 5: G83
   - Position 6: B68

## Cautions
- Assumes consistent rearrangement rules across identical key-color-case combinations.
- May fail if queue state changes independently of key presses (e.g., inter-color interactions not accounted for).
- The same key and case always use the same rearrangement rule, so rules derived from specific trajectories (e.g., H17) must be applied consistently.