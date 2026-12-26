# Button Press Track Edit Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by analyzing the pre-press relationship state of the button's assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair (K1: AB, K2: CD, K3: BE)
2. Classify the pre-press relationship state of the inspection pair (direct/indirect/disconnected)
3. Apply the rule-based edit:
   - Direct: Remove the inspection pair's track
   - Indirect: Remove a track in the indirect path
   - Disconnected: Add a track to create indirect connectivity
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From "button-effect-relationship-map": 
  - For K3, when the inspection pair BE is in a "direct" state, the operation is to remove the BE track
  - Direct relationships trigger removal of the inspection pair's track
  - All other tracks remain unchanged regardless of the operation

## Execution Checklist
1. Confirm current track map: AB, AD, AE, BC, BD, BE, CD
2. Identify K3's inspection pair: BE
3. Classify BE relationship: Direct (track BE exists)
4. Apply rule: Remove BE track
5. Final track map: AB, AD, AE, BC, BD, CD

## Cautions
- Assumes consistent button behavior across states as defined by the rule table
- Requires explicit rule definitions for deterministic outcomes
- Does not account for implicit connection paths beyond direct tracks

Current observations and environment feedback always override this skill.