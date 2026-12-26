# Queue Prediction for K2 (Blue) in BOTH_LEFT Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when both blue cards are in the left half (positions 1-3), based on observed transformation patterns.

## Possible Strategies
1. Identify blue cards in the queue (B55 and B11)
2. Confirm they are in positions 1-3 (BOTH_LEFT case)
3. Apply the K2 transformation rule for BOTH_LEFT configuration
4. Compute new queue state based on observed pattern

## Retrieved Lessons
- From `state-prediction-q06-h15`: When both blue cards are in the left half, pressing K2 swaps them to positions 2 and 4 while shifting adjacent cards accordingly.
- From `state-prediction-q06-h13`: K2 swaps blue cards in the left half to positions 2 and 4.
- From `color-distribution-based-rearrangement`: Use key-specific rules for position cases.

## Execution Checklist
1. **Validate Position Case**: Confirm both blue cards are in positions 1-3 (BOTH_LEFT)
   - Current queue: B55 (pos1), R76 (pos2), B11 (pos3) → Valid case
2. **Apply K2 Transformation**:
   - Move leftmost blue card (B55 at pos1) to position 2
   - Move rightmost blue card (B11 at pos3) to position 4
   - Shift displaced cards:
     - R76 (pos2) → pos1
     - G48 (pos4) → pos3
3. **Compute Resulting Queue**:
   - New positions:
     - 1: R76 (from pos2)
     - 2: B55 (from pos1)
     - 3: G48 (from pos4)
     - 4: B11 (from pos3)
     - 5: G65 (unchanged)
     - 6: R68 (unchanged)

## Cautions
- This rule is specific to K2 and the BOTH_LEFT case. Do not apply to other keys or position cases.
- Transformation pattern is based on limited observations; untested variations may exist.
- If blue cards are not in BOTH_LEFT configuration, this skill is not applicable.

Current observations and environment feedback always override this skill.