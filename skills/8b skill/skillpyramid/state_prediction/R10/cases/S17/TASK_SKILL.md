# Track State Prediction After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after a button press by analyzing pre-press relationships and applying toggle logic to the inspection pair.

## Possible Strategies
1. Use track-toggle-classification to determine pre-press relationship
2. Apply the button's toggle effect to the inspection pair
3. Verify resulting track configuration against network connectivity rules

## Retrieved Lessons
- track-toggle-classification: 
  - Pre-press classification depends on track presence/absence
  - Only direct tracks are affected by button presses
  - Indirect connections are not considered for classification

## Execution Checklist
- Verify current tracks contain AB (inspection pair for K1)
- Confirm AB track exists in before state (it does)
- Apply K1 toggle: remove AB track
- Verify resulting tracks: AC, AD, AE, BC, BD, BE, CE remain
- Check connectivity for AB pair after removal (now disconnected)

## Cautions
- Assumes deterministic toggle behavior for K1
- Requires verification of network connectivity after track modification
- Does not account for indirect connections formed by other tracks

Current observations and environment feedback always override this skill.