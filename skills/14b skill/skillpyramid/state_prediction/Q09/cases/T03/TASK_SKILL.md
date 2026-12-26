# K3 Green Split Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) when the green cards are in a split configuration (one in positions 1–3, one in 4–6).

## Possible Strategies
Apply the K3 green split rearrangement rule: move the left green card to position 4 and the right green card to position 6 while maintaining all other card positions unchanged.

## Retrieved Lessons
- **k3-green-split-rearrangement**: Provides atomic rule for K3 split configuration (move left green to position 4 and right green to position 6).
- **state-prediction-q09-h04**: Contextual instance knowledge for K3 split handling.
- **state-prediction-q09-h02**: Optimization patterns for position mapping during split cases.

## Execution Checklist
1. Identify the positions of both green cards in the current queue.
2. Confirm the position case is SPLIT (one green in positions 1–3, one in 4–6).
3. Apply the K3 split rule: 
   - Move the left green card (from positions 1–3) to position 4.
   - Move the right green card (from positions 4–6) to position 6.
   - Maintain all other card positions unchanged.
4. Construct the new queue state by copying cards from the original queue in the order: [1, 2, 4, 5, 6, 3].

## Cautions
- Requires exact rule table for K3 split configuration.
- May fail if position case is misclassified (e.g., BOTH_LEFT or BOTH_RIGHT instead of SPLIT).
- Budget constraints apply (pressing K3 consumes one action).

Current observations and environment feedback always override this skill.