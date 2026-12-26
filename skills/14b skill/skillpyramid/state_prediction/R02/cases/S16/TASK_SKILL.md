# Track Edit Predictor for K1 (AB)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (AB) by evaluating the pre-press relationship between A and B and applying the corresponding rule-based edit.

## Possible Strategies
1. Classify the pre-press relationship between A and B (direct, indirect, disconnected)
2. Apply the rule for K1 based on the relationship classification
3. Modify the track map accordingly while preserving all other tracks

## Retrieved Lessons
- From state-prediction-r02-h04: K1 has specific rules for different relationships - when AB is direct, the rule is to add CD
- From state-prediction-r02-h13: K1's effect depends on the pre-press relationship state
- From state-prediction-r02-h18: Relationship evaluation must be done before applying the edit

## Execution Checklist
1. Confirm current track map: AB, AD, AE, BC, BD, BE, CE
2. Classify relationship between A and B:
   - Direct (AB track exists)
3. Apply K1 rule for direct AB relationship:
   - Add CD track to the map
4. Ensure no other tracks are modified

## Cautions
- This rule applies only when AB is classified as direct
- The rule to add CD is specific to K1 when AB is direct
- No other tracks should be modified except CD
- Always verify the relationship classification before applying the edit

Current observations and environment feedback always override this skill.