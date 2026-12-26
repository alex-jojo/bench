# Queue Prediction for K2 (Blue) - BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Blue) when both blue cards are in positions 1-3 (BOTH_LEFT).

## Possible Strategies
1. Identify the positions of both blue cards in the current queue
2. Confirm they fall in the BOTH_LEFT branch (positions 1-3)
3. Apply the K2-BOTH_LEFT rearrangement rule:
   - Move the right blue card (position 3) to position 6
   - Move the card at position 3 to position 2

## Retrieved Lessons
- From state-prediction-q09-h11: When K2 is pressed with blue cards in BOTH_LEFT (positions 1-3), the right blue card moves to position 6 and the card at position 3 moves to position 2.
- From state-prediction-q09-h04: For K2-BOTH_LEFT, the second blue card (rightmost) is moved to position 6 while the card at position 3 is moved to position 2.

## Execution Checklist
1. Verify the current queue: [G12, B91, B4, G36, R10, R21]
2. Identify blue cards: B91 (position 2), B4 (position 3)
3. Confirm BOTH_LEFT condition (positions 2-3 within 1-3)
4. Apply K2-BOTH_LEFT rule:
   - Move B4 (position 3) to position 6
   - Move card at position 3 (B4) to position 2
5. Resulting queue: [G12, B4, B91, G36, R10, B4]

## Cautions
- This rule assumes consistent application of K2-BOTH_LEFT behavior observed in previous trajectories
- The move operation for position 3 may involve a card swap that needs careful tracking
- If the rule produces duplicate cards, it indicates a need to re-examine the rule application

Current observations and environment feedback always override this skill.