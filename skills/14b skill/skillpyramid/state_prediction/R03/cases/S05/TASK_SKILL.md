# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a button press (K1, K2, K3) based on pre-press relationship between inspection pair stations (direct/indirect/disconnected).

## Possible Strategies
1. Determine pre-press relationship between inspection pair (BE for K3)
2. Apply toggle logic based on relationship type:
   - Direct: Toggle the pair's direct track (BE)
   - Indirect: Toggle a connected track (e.g., BC, DE)
   - Disconnected: Toggle a connecting track (e.g., BE)

## Retrieved Lessons
- button-toggle-state-dependent-track: Toggle logic depends on pre-press relationship classification
- state-prediction-r03-h03: K3 toggles DE when BE is indirectly connected (via C)
- state-prediction-r03-h19: K3 toggles tracks connected to BE pair based on relationship

## Execution Checklist
1. Identify inspection pair for K3: BE
2. Analyze connectivity between B and E:
   - Current tracks: AB, AC, AD, AE, BC, CE, DE
   - B-E path: B-C-E (indirect connection)
   - No direct BE track
3. Classify relationship: indirect
4. Apply toggle for indirect relationship:
   - From h03 example: K3 toggles DE when BE is indirectly connected
   - DE is present in current tracks → remove DE

## Cautions
- Same button may have different effects in different states
- Requires precise pre-press relationship analysis
- Does not handle edge cases with multiple valid toggle options

Current observations and environment feedback always override this skill.