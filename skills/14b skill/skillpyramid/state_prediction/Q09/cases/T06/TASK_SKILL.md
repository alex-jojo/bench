# Queue Prediction for K3 Green BOTH_RIGHT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (Green) when both green cards are in positions 4-6 (BOTH_RIGHT case).

## Possible Strategies
Apply the K3-specific rearrangement rule for green cards in BOTH_RIGHT position case using pre-registered transformation patterns:
- Move both green cards to positions 2 and 4
- Shift cards originally in positions 2 and 4 to positions 5 and 6

## Retrieved Lessons
- **k3-green-split-rearrangement**: Provides base pattern for K3 green card manipulation
- **state-prediction-q09-h04**: Demonstrates application of position case rules to queue transformation
- **state-prediction-q09-h02**: Shows optimization patterns for green card rearrangement

## Execution Checklist
1. Verify green cards are in positions 4-6 (BOTH_RIGHT)
2. Identify green cards at positions 5 (G81) and 6 (G70)
3. Move G81 to position 2 and G70 to position 4
4. Shift cards originally in positions 2 (R56) and 4 (B96) to positions 5 and 6
5. Confirm resulting queue: [R15, G81, B33, G70, R56, B96]

## Cautions
- No explicit rule table provided, relying on pre-registered patterns
- Assumes consistent rearrangement rules for same key/position case combinations
- Does not account for potential rule variations across different instance IDs

Current observations and environment feedback always override this skill.