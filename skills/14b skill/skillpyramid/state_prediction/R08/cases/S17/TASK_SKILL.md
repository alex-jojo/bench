# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press, focusing on toggling the inspection pair's track based on pre-press connectivity while preserving all other tracks.

## Possible Strategies
1. Analyze initial track configuration for the inspection pair (AB for K1)
2. Classify pre-press relationship as direct/indirect/disconnected
3. Toggle the track between the pair (remove if direct, add if indirect/disconnected)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- The core toggle logic is encapsulated in the `button-toggle-inspection-pair-track` skill, which removes a direct track or adds an absent one
- Historical data shows K1 consistently toggles AB track based on its pre-press state
- Anomalies like unintended track modifications exist but do not invalidate the core rule

## Execution Checklist
1. Verify initial track configuration contains AB (direct connection)
2. Apply toggle: Remove AB track since it's present
3. Confirm no other tracks are modified (AC, AD, AE, BC, BD, BE, CE remain unchanged)
4. Final track list should exclude AB but include all other original tracks

## Cautions
- Same button may have different effects in different initial states
- Verify pre-press relationship before applying toggle
- Historical anomalies (e.g., K2 adding AC instead of CD) suggest potential edge cases not fully explained by the core rule

Current observations and environment feedback always override this skill.