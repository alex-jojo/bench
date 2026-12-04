# Track Toggle Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB inspection pair) by toggling the appropriate track based on the pre-press relationship between A and B.

## Possible Strategies
1. Analyze current track configuration to determine relationship between A and B
2. Apply toggle operation based on relationship classification (direct/indirect/disconnected)
3. Generate updated track list with one modification

## Retrieved Lessons
- From `button-toggle-state-dependent-track`: Toggle track based on pre-press relationship
- From `state-prediction-r03-h03`: Direct relationship toggles the direct track (AB), indirect toggles connected tracks, disconnected toggles connecting tracks

## Execution Checklist
1. Confirm inspection pair for K1 is AB
2. Check current tracks: AB is present (direct connection)
3. Apply toggle: Remove AB track (since it's direct and present)
4. Maintain all other tracks unchanged

## Cautions
- Same button may have different effects in different initial states
- Must verify pre-press relationship before applying toggle
- Only the inspection pair's track (AB) is modified in this case

Current observations and environment feedback always override this skill.