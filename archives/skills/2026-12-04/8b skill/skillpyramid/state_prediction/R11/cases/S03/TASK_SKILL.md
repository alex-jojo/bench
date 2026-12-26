# Predict Track State Before Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the relationship between stations (direct, indirect, or disconnected) before pressing a button, based on the current track configuration and inspection pair assignments.

## Possible Strategies
1. Identify the button press and its assigned station pair (e.g., K1 → AB).
2. Check if the track between the pair exists in the current map.
3. If the track is absent, analyze connectivity through other stations to determine indirect or disconnected status.

## Retrieved Lessons
- **track-relationship-classification**: Uses track presence and connectivity rules to classify relationships.
- **state-prediction-r11-h19**: Assumes deterministic toggle behavior for inspection pairs.
- **state-prediction-r11-h17**: Emphasizes analyzing updated track states for connectivity.

## Execution Checklist
- **Verify current tracks**: Confirm AB is not present in the initial observation.
- **Check indirect paths**: A is connected to C/D/E; B is connected to C/D. A and B share common connections (C/D), ensuring indirect connectivity.
- **Classification**: Since AB is absent but indirect paths exist, classify as "indirect".

## Cautions
- The classification is based solely on pre-press state. Post-press changes (e.g., adding AB) are not considered here.
- Ensure no other tracks are modified during analysis, as the button press only toggles the inspection pair.

Current observations and environment feedback always override this skill.