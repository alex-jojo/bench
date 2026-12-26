# Queue Prediction for K3 Press with Green Cards in BOTH_LEFT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting queue state after pressing K3 when both green cards are in positions 1-3 (BOTH_LEFT)

## Possible Strategies
Apply the branch-specific rule for K3/G/BOTH_LEFT identified in state-prediction-q01-h16: move the leftmost green card to the end of the queue while maintaining the relative order of other cards.

## Retrieved Lessons
- From *state-prediction-q01-h16*: When K3 is pressed and both green cards are in the left half (BOTH_LEFT), move the leftmost green card to the end of the queue. This was observed in trajectory H16 where G67 at position 1 was moved to position 6.

## Execution Checklist
1. Confirm both green cards are in positions 1-3 (BOTH_LEFT)
2. Identify the leftmost green card (earlier position)
3. Remove the leftmost green card from its current position
4. Insert it at the end of the queue (position 6)
5. Maintain the relative order of all other cards

## Cautions
- This rule only applies when green cards are in BOTH_LEFT positions. Other branches (SPLIT, BOTH_RIGHT) require different rules not tested here.
- The rule was observed in trajectory H16 but may need verification with additional data.
- Ensure the queue maintains exactly six cards with two of each color after the operation.

Current observations and environment feedback always override this skill.