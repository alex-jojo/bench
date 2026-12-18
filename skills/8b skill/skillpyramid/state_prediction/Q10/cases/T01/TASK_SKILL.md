# K2-BOTH_LEFT Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the queue state after pressing K2 (B) when both B cards are in the left half (positions 1-3) using predefined rearrangement rules.

## Possible Strategies
1. Confirm B cards are in positions 1-3 (BOTH_LEFT)
2. Apply K2's BOTH_LEFT rule: move left B to position 6, right B to position 2
3. Generate next_state by reordering queue according to rule

## Retrieved Lessons
- **position-case-detection-and-rearrangement**: K2 BOTH_LEFT rule specifies moving left B to position 6 and right B to position 2
- **state-prediction-q10-h07**: Shared logic for K1/K2/K3 rearrangement with consistent case detection

## Execution Checklist
- **Verify Position Case**: Confirm B cards are in positions 1-3 (current queue: B44[1], B12[2])
- **Apply Rule**: 
  - Move left B (B44) from position 1 → position 6
  - Right B (B12) remains in position 2
- **Update Queue**: 
  - New positions: [R43, B12, G18, G34, R94, B44]

## Cautions
- Assumes fixed rearrangement rule for K2/BOTH_LEFT
- Requires accurate position case detection
- No action needed as the rule directly maps to the observed case

Current observations and environment feedback always override this skill.