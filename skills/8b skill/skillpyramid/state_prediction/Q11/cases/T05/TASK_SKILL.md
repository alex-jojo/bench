# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 when the color B is in a SPLIT position state.

## Possible Strategies
1. Identify the positions of both B cards in the current queue.
2. Apply the color-position-swap rule for SPLIT state (move right-half B card to left half immediately before left card's position).
3. Validate the new queue configuration based on the rearrangement rules.

## Retrieved Lessons
- **color-position-swap**: For SPLIT state, move the right-half card to the left half immediately before the left card's original position.
- **state-prediction-q11-h03**: Confirmed that SPLIT case moves right card to left half, adjusting positions accordingly.
- **state-prediction-q11-h16**: K3/B SPLIT case results in right card moving to left half.

## Execution Checklist
1. **Identify B card positions**: Current queue has B39 (position 1) and B87 (position 5) → SPLIT state.
2. **Apply SPLIT rule**: Move B87 (position 5) to left half immediately before B39's position (position 1). Since B39 is at position 1, B87 moves to position 1, pushing B39 to position 2.
3. **Validate new queue**: Resulting queue is [B87, B39, G5, R58, R87, G48].

## Cautions
- Assumes the SPLIT rule applies consistently as observed in state-prediction-q11-h03.
- No further verification steps are included as the task requires only the prediction.
Current observations and environment feedback always override this skill.