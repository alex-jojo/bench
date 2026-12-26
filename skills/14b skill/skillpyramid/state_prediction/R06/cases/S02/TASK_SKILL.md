# Track Modification Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press based on inspection pair relationships and rule tables

## Possible Strategies
1. Classify the inspection pair's pre-press relationship (direct/indirect/disconnected)
2. Retrieve the rule table entry for [button][relationship]
3. Apply the track addition/removal operation
4. Generate the final track set by modifying the current tracks

## Retrieved Lessons
- From state-prediction-r06-h11: When K2 (CD) is pressed and CD is direct, add BC
- From state-prediction-r06-h16: K2 adds BC when CD is direct
- From state-prediction-r06-h03: K2 adds DE when CD is disconnected, removes AC when CD is indirectly connected

## Execution Checklist
1. **Classify CD relationship**:
   - Current tracks include CD → direct connection
2. **Apply rule for K2 (CD) with direct relationship**:
   - Add BC track (per rules in H11, H16)
3. **Update track map**:
   - Add BC to existing tracks [AB, AC, AD, BD, BE, CD, CE]
   - No other tracks are modified

## Cautions
- Rules assume consistent button-relationship mappings
- Requires explicit rule definitions for all scenarios
- May fail if rule tables are incomplete or relationships are misclassified

Current observations and environment feedback always override this skill.