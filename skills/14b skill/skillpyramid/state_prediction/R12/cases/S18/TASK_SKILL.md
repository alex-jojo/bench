# Predict Track Edit for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after pressing K1 button, based on the pre-press relationship between stations A and B.

## Possible Strategies
1. Classify AB relationship (direct/indirect/disconnected) using current track state
2. Apply rule for K1+[relationship] from validated patterns:
   - Direct AB: Remove BE (per state-prediction-r12-h12 and h02)
   - Indirect AB: Add AB (per state-prediction-r12-h12)
   - Disconnected AB: Add AE (per state-prediction-r12-h12)

## Retrieved Lessons
- From state-prediction-r12-h12: K1 removes BE when AB is direct (observed in step 3)
- From state-prediction-r12-h02: K1 removes BE when AB is direct (observed in step 3)
- From state-prediction-r12-h20: Direct relationships trigger removal of inspection pair's track (though this was AB in some cases)

## Execution Checklist
1. Confirm current tracks: AB, AC, AD, AE, BC, BD, BE, DE
2. Determine AB relationship:
   - Direct: AB track exists
3. Apply rule for K1+direct:
   - Remove BE track
4. Maintain all other tracks unchanged

## Cautions
- This rule assumes consistent edit patterns across states
- Only applies to K1 button press with AB inspection pair
- Requires explicit rule table for action-relationship mappings

Current observations and environment feedback always override this skill.