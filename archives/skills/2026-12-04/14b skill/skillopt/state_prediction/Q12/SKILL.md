

## Key-Color Position Analysis
1. For the selected key, identify both cards of its assigned color
2. Check their positions:
   - BOTH_LEFT: both in positions 1-3
   - BOTH_RIGHT: both in positions 4-6
   - SPLIT: one in 1-3 and one in 4-6
3. Use this classification to determine the rearrangement rule

## Key-Specific Rearrangement Rules
When using a key, apply these rules based on card positions:
- **BOTH_LEFT**: Swap the two cards in positions 1-3
- **BOTH_RIGHT**: Swap the two cards in positions 4-6
- **SPLIT**: Move the left card to position 4 and the right card to position 1

## Case-Specific Rearrangement Rules
Each key+case combination (e.g., K1+BOTH_LEFT) follows a fixed rearrangement pattern. Use the same action for identical key+case scenarios across different states.

## Positional Consistency
Maintain awareness of card positions relative to the queue halves (positions 1-3 vs 4-6) when determining the case for any key press.
