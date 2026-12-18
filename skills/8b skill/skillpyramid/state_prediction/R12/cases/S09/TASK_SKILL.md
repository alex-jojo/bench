# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the connectivity of its inspection pair.

## Possible Strategies
1. Identify the inspection pair relationship from the button
2. Check if the target track exists in the current map
3. Apply the track toggle operation (add/remove)
4. Analyze connectivity before and after the change

## Retrieved Lessons
- Button presses toggle tracks related to their inspection pairs (state-prediction-r12-h12)
- Edits target the specific track defined by the inspection pair (state-prediction-r12-h07)
- Connectivity classification depends on existing routes (state-prediction-r12-h03)

## Execution Checklist
- Verify current track state contains the inspection pair track
- Determine if the track exists (present/absent)
- Apply toggle operation (add if absent, remove if present)
- Analyze pre-press connectivity for the inspection pair
- Check for direct/indirect/disconnected relationships based on existing tracks

## Cautions
- Assumes consistent button behavior across states
- Requires accurate initial track state verification
- Connectivity analysis must consider all existing tracks
Current observations and environment feedback always override this skill.