# Track Edit Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (AB) based on the pre-press relationship classification of stations A and B, applying predefined button-specific edit rules.

## Possible Strategies
1. Classify the pre-press relationship between A and B (direct/indirect/disconnected)
2. Apply K1's predefined edit operation for that relationship state
3. Modify the track map accordingly while preserving all other tracks

## Retrieved Lessons
- From state-prediction-r02-h03: When K1 is pressed and AB is direct, add CD to the track map
- From state-prediction-r02-h13: K1's behavior depends on the pre-press relationship state of AB
- From state-prediction-r02-h15: K1 has specific rules for different relationship states (disconnected, indirect, direct)

## Execution Checklist
1. Confirm current track map contains AB (direct connection exists)
2. Identify K1's edit rule for direct AB relationship (add CD)
3. Add CD to the track map while preserving all existing tracks
4. Verify no other tracks were modified

## Cautions
- Assumes consistent edit operations for same button/relationship pairs
- Requires explicit rule table for action-relationship mappings
- May fail if relationship classification is incorrect
- Rule for direct AB connection (add CD) is inferred from trajectory H03 and may require validation

Current observations and environment feedback always override this skill.