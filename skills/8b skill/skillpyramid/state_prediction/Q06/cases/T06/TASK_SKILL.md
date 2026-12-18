# Predict K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a SPLIT color case for red cards (R), based on pre-defined transformation patterns.

## Possible Strategies
1. Identify positions of both red cards in the current queue.
2. Apply the SPLIT case rule for K3 (R): move the left R card to position 1 and the right R card to position 4.
3. Generate the new queue order based on the transformation pattern.

## Retrieved Lessons
- **K3 SPLIT Rule**: Move the left R card to position 1 and the right R card to position 4 (confirmed in `state-prediction-q06-h15` and `state-prediction-q06-h06`).
- **Position Detection**: Ensure accurate identification of left and right halves (positions 1–3 vs. 4–6).

## Execution Checklist
1. **Identify Red Card Positions**: 
   - Current queue: `G97 R73 G27 B92 R93 B58`
   - Red cards at positions 2 (R73) and 5 (R93) → SPLIT case.
2. **Apply K3 SPLIT Rule**: 
   - Move R73 (position 2) to position 1.
   - Move R93 (position 5) to position 4.
3. **Generate New Queue**:
   - New positions: 
     - Position 1: R73 (from 2)
     - Position 2: G97 (original position 1)
     - Position 3: G27 (original position 3)
     - Position 4: R93 (from 5)
     - Position 5: B92 (original position 4)
     - Position 6: B58 (original position 6)
   - Resulting queue: `R73 G97 G27 R93 B92 B58`.

## Cautions
- **Rule Consistency**: Assumes the same rule applies for K3 SPLIT across all cases (as per `state-prediction-q06-h15` and `state-prediction-q06-h06`).
- **Position Accuracy**: Incorrect identification of left/right halves may lead to wrong transformations.
- **No Generalization**: Rules are specific to the observed cases in the trajectory; untested scenarios may behave differently.

Current observations and environment feedback always override this skill.