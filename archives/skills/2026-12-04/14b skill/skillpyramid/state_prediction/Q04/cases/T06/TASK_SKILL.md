# Key-Color Queue Prediction for K2 (Green) - BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when both green cards are in the right half (positions 4-6)

## Possible Strategies
1. Identify both green cards in the current queue
2. Confirm they are in BOTH_RIGHT (positions 4-6)
3. Apply the K2 rule for this configuration: move the rightmost green card to position 1
4. Shift remaining cards rightward to accommodate the move

## Retrieved Lessons
- From state-prediction-q04-h02: When both green cards are in the right half (BOTH_RIGHT), pressing K2 moves the rightmost green card to position 1 (e.g., G98 moved from position 6 to 1 in trajectory H02)
- From state-prediction-q04-h05: K2's rule for green cards in BOTH_RIGHT is not explicitly documented but inferred from observed behavior

## Execution Checklist
1. Verify current queue: [B85, R37, B13, R94, G63, G62]
2. Confirm green cards at positions 5 (G63) and 6 (G62)
3. Identify rightmost green card (position 6: G62)
4. Move G62 to position 1
5. Shift remaining cards rightward:
   - Original positions 1-5 become positions 2-6
   - Final queue: [G62, B85, R37, B13, R94, G63]

## Cautions
- This rule applies only when green cards are in BOTH_RIGHT configuration
- No evidence exists for K2 behavior when green cards are in BOTH_LEFT or SPLIT configurations
- Always verify the current queue state before applying the rule

Current observations and environment feedback always override this skill.