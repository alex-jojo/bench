# Queue Prediction for K2 (BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the card queue state after pressing K2 when both blue cards are in the right half (positions 4-6).

## Possible Strategies
Identify blue cards in the right half, apply K2's BOTH_RIGHT rule (move leftmost blue in right half to front), and validate against observed patterns from previous trajectories.

## Retrieved Lessons
- From *state-prediction-q01-h01*: When K2 is pressed and both blue cards are in the right half (positions 4-6), move the leftmost blue card in that half to the front of the queue.
- From *state-prediction-q01-h02*: Confirms K2's BOTH_RIGHT behavior involves moving the leftmost blue card in the right half to the front.

## Execution Checklist
1. Confirm blue cards are in positions 4-6 (BOTH_RIGHT case)
2. Identify the leftmost blue card in the right half (position 4 or 5)
3. Move that card to the front of the queue
4. Shift other cards rightward to fill the vacancy

## Cautions
- This rule applies only when blue cards are in BOTH_RIGHT positions (positions 4-6)
- No evidence exists for K2's behavior when blue cards are in BOTH_LEFT or SPLIT configurations
- Always verify against the current queue state before executing

Current observations and environment feedback always override this skill.