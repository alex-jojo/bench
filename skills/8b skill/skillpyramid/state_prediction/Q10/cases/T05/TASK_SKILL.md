# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the queue state after pressing K2 (color B) with a split position case, applying predefined rearrangement rules for B cards.

## Possible Strategies
1. Identify positions of both B cards in the current queue
2. Confirm split case (one B in first three positions, one in last three)
3. Apply K2's split case rearrangement rule to generate next_state
4. Output predicted queue configuration

## Retrieved Lessons
- **position-case-detection-and-rearrangement**: K2 (B) SPLIT case requires moving left B to position 2 and right B to position 5
- **state-prediction-q10-h11**: Confirms K2 split case transformation logic
- **state-prediction-q10-h07**: Validates shared logic for color-based rearrangement

## Execution Checklist
1. **Identify B Positions**: Current queue has B26 (position 1) and B62 (position 6)
2. **Confirm Split Case**: One B in positions 1-3 (B26), one in 4-6 (B62)
3. **Apply K2 Split Rule**: 
   - Move left B (B26) to position 2
   - Move right B (B62) to position 5
4. **Update Queue**: 
   - Position 1: G93 (original position 2)
   - Position 2: B26 (original position 1)
   - Position 3: R22 (original position 3)
   - Position 4: G47 (original position 4)
   - Position 5: B62 (original position 6)
   - Position 6: R78 (original position 5)

## Cautions
- Assumes pre-defined rearrangement rules for K2 split case
- Requires accurate initial position detection
- No action space commands needed for prediction

Current observations and environment feedback always override this skill.