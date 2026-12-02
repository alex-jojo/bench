# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (R inspection) with SPLIT position case, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Determine their positions relative to the SPLIT case (one in first half, one in second half).
3. Apply the SPLIT rearrangement rule for K2: move the right card to the first half and the left card to the second half.
4. Generate the predicted queue state after rearrangement.

## Retrieved Lessons
- **key-press-color-position-adjustment**: Provides color-specific rules for SPLIT case with K2 (R).
- **state-prediction-q07-h15**: Guides color-position rearrangement based on case.
- **state-prediction-q07-h11**: Ensures consistent application of rearrangement rules for K2.

## Execution Checklist
1. **Locate R cards**: Confirm the two R cards in the current queue (R83 at position 3, R15 at position 5).
2. **Determine position case**: Verify one R card is in first half (positions 1-3), the other in second half (positions 4-6).
3. **Apply SPLIT rule for K2**: 
   - Move the right card (R15) from position 5 to first half.
   - Move the left card (R83) from position 3 to second half.
4. **Generate predicted queue**: Swap R83 and R15 to positions 5 and 3, respectively.

## Cautions
- Ensure the same key/case uses consistent rearrangement rules (e.g., SPLIT for K2 must swap right-to-left across halves).
- Verify R cards are indeed in SPLIT positions before applying the swap.
- If the queue remains unchanged, the action still costs one budget. 
- Current observations and environment feedback always override this skill.