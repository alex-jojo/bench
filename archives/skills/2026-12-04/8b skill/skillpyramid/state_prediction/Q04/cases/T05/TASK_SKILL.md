# Predict Split Case B Queue Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) in a SPLIT configuration by applying the split-case rearrangement rule with known exceptions for K3.

## Possible Strategies
1. Confirm the current B card positions in the queue.
2. Apply the split-case rearrangement rule for K3, moving the right B card to the left half while preserving the left B card's position.
3. Handle the exception noted for K3 (B) by verifying the right card's movement to the left half.

## Retrieved Lessons
- **split-case-right-to-left**: Moves the right card of the inspected color to the left half during SPLIT configuration.
- **state-prediction-q04-h15**: Notes an exception for K3 (B) where the right card may move to the right half, but the primary rule is to move it to the left half.
- **state-prediction-q04-h04**: Confirms consistent SPLIT rearrangement for K3 (B) by moving the right card to the left half.

## Execution Checklist
1. **Identify B card positions**: 
   - Current queue: B71 (pos1), G51 (pos2), R45 (pos3), R71 (pos4), G42 (pos5), B52 (pos6).
   - B cards are in positions 1 (left half) and 6 (right half) → SPLIT configuration.

2. **Apply split-case rule for K3 (B)**:
   - Move the right B card (pos6) to the left half.
   - Preserve the left B card's position (pos1).

3. **Adjust queue**:
   - Insert B52 (right card) into the left half at position 2, pushing G51 to position 3.
   - Final queue: B71 (pos1), B52 (pos2), G51 (pos3), R45 (pos4), R71 (pos5), G42 (pos6).

## Cautions
- Assumes the split-case rule applies consistently for K3 (B) despite noted exceptions.
- Verify the right card's movement to the left half before confirming the new queue state.
- The left card's position must remain unchanged during rearrangement.