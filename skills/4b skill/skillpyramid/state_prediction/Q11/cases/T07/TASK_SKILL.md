# Key-Driven Queue Rearrangement Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a SPLIT case, applying the Green (G) color-specific rule for split positions.

## Possible Strategies
1. Identify the two Green cards in the current queue.
2. Verify their positions (one in the left half, one in the right half).
3. Apply the SPLIT rule for K2 (Green): move the left Green card to position 3, and the right Green card to position 5.
4. Generate the resulting queue state.

## Retrieved Lessons
- **SPLIT Rule for K2 (Green)**: When split, the left Green card moves to position 3, and the right Green card moves to position 5 (from state-prediction-q11-h07).
- **Color-Specific Rearrangement Logic**: Green cards are rearranged based on their positions relative to the left and right halves (from state-prediction-q11-h06).

## Execution Checklist
1. **Identify Green cards**: Check the current queue for two Green cards (G11 and G31 in this case).
2. **Verify positions**: Confirm one Green card is in the left half (position 1) and the other in the right half (position 5).
3. **Apply SPLIT rule**:
   - Move the left Green card (G11) from position 1 to position 3.
   - Leave the right Green card (G31) at position 5 (as per the rule).
4. **Rearrange the queue**: Shift other cards to fill the empty positions created by the swap.
5. **Output the modified queue**.

## Cautions
- Assumes the SPLIT case is correctly identified and that the key's color has exactly two cards in the queue.
- Overriding rules may apply if the environment feedback contradicts the framework.
- The action costs one budget, even if the queue remains unchanged.

Current observations and environment feedback always override this skill.