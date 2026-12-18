# Predict K2 Split Color Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color G) in a split case by applying specific rearrangement rules.

## Possible Strategies
1. Identify G card positions in the current queue
2. Apply split-case rearrangement rules for K2 (G) by moving the right-half G card to position 3
3. Calculate the new queue order after applying the transformation

## Retrieved Lessons
- For K2 (G) in split cases, the right card (in positions 4-6) is moved to position 3, shifting the original position 3 card to position 4
- This follows the pattern described in `move-right-card-to-left-half-in-split-cases` for G cards
- Confirmed by `state-prediction-q04-h20` where split case handling for K2 moves the right card to position 3

## Execution Checklist
1. **Identify G positions**: Current queue has G45 (position 1) and G34 (position 4) - split case confirmed
2. **Move right G card**: Take G34 from position 4 and place it in position 3
3. **Shift affected cards**: Move original position 3 card (B95) to position 4
4. **Final queue**: [G45, R64, G34, B95, B37, R89]

## Cautions
- Assumes consistent application of split-case rules for K2
- Requires accurate initial position detection
- No evidence for other cases (BOTH_LEFT/BOTH_RIGHT) for K2
Current observations and environment feedback always override this skill.