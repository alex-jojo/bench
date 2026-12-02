# Button Press Track State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the connectivity classification (direct/indirect/disconnected) for the inspection pair before applying the button press, using track toggle logic and current map state.

## Possible Strategies
1. Confirm the inspection pair for the pressed button (K1: AB)
2. Verify the current track state of the inspection pair (AB is present)
3. Evaluate connectivity classification based on pre-press track configuration

## Retrieved Lessons
- **state-prediction-r03-h02**: Toggles tracks assigned to button presses and evaluates connectivity classification based on the resulting map state.
- **state-prediction-r03-h14**: Analyzes the updated track state to classify station pairs after applying track toggle operations.
- **state-prediction-r03-h06**: Evaluates how button presses alter track states and classify station relationships based on updated connectivity.

## Execution Checklist
- **Confirm inspection pair**: K1 is assigned to AB.
- **Check current track state**: AB is present in the initial observation.
- **Classify connectivity**: Since AB is directly connected, classification is **direct**.
- **Validate no unintended changes**: Ensure only the inspection pair track is modified (no other tracks are altered).

## Cautions
- Assumes the track toggle mechanism only affects the inspection pair track.
- Requires accurate initial observation of the map state.
- Does not account for indirect paths in pre-press classification (only direct track presence matters).

Current observations and environment feedback always override this skill.