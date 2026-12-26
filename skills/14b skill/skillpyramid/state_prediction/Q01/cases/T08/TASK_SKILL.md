# Queue Prediction for K2 (Blue) - BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when both blue cards are in positions 1-3 (BOTH_LEFT case)

## Possible Strategies
1. Identify the two blue cards in the queue
2. Confirm they are in positions 1-3 (BOTH_LEFT)
3. Apply the K2/BOTH_LEFT rule: move the right-side blue card to the end of the queue
4. Maintain the order of all other cards

## Retrieved Lessons
- From *state-prediction-q01-h12*: When K2 is pressed and blue cards are in BOTH_LEFT, move the right-side blue card to the end (e.g., B65 at position 2 and B89 at 3 → B89 moves to position 6)
- From *state-prediction-q01-h07*: Confirmed K2/BOTH_LEFT pattern of moving the right blue card to the end

## Execution Checklist
1. Verify the queue contains exactly two blue cards (B76 and B63 in this case)
2. Confirm both blue cards are in positions 1-3 (B76 at position 1, B63 at position 2)
3. Identify the right-side blue card (position 2: B63)
4. Move B63 to position 6 while maintaining the order of other cards
5. Resulting queue: [B76, R16, R25, G36, G31, B63]

## Cautions
- This rule applies only when blue cards are in BOTH_LEFT positions (1-3)
- The rule assumes no other concurrent transformations are active
- If blue cards are not in BOTH_LEFT positions, this rule does not apply
- The queue must maintain exactly two cards of each color after transformation

Current observations and environment feedback always override this skill.