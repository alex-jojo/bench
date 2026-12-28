# Color-Position Queue Rearrangement through Key Presses (K2, BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with BOTH_LEFT case, focusing on rearranging red cards in the first three positions.

## Possible Strategies
1. **Identify Red Cards**: Locate both red cards in the current queue.
2. **Confirm Case**: Verify that both red cards are in positions 1-3 (BOTH_LEFT).
3. **Apply Rule**: Swap the red cards with the card in position 4 (as per K2's BOTH_LEFT rule).
4. **Generate Next State**: Rearrange the queue according to the rule, ensuring consistency for the same key and branch.

## Retrieved Lessons
- **color-position-queue-rearrangement**: Color-based rearrangement logic for K1/G, K2/R, and K3/B.
- **key-press-queue-rearrangement-color-position**: Case-specific rules for K2/R with BOTH_LEFT.
- **state-prediction-q08-h17**: Instance-specific rule for K2/R with BOTH_LEFT: swap red cards with position 4.

## Execution Checklist
1. **Locate Red Cards**: Check positions 1-3 for both red cards (R92, R18 in current queue).
2. **Confirm Case**: Both red cards are in positions 1-3 (BOTH_LEFT).
3. **Swap with Position 4**: 
   - Current position 4: G1.
   - Swap R92 (position 1) with G1 (position 4).
   - Resulting queue: [G1, R18, B80, R92, B82, G80].
4. **Validate**: Ensure the new queue matches the predicted state after the key press.

## Cautions
- Assumes the rule for K2/R with BOTH_LEFT is to swap red cards with position 4 (as per state-prediction-q08-h17).
- Does not account for dynamic rule changes during execution.
- The same key and case must use the same rearrangement rule across all instances.
- Current observations and environment feedback always override this skill.