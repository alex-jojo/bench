# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press, specifically for K1 (AB) in the given context.

## Possible Strategies
Toggle the track between the button's assigned pair (AB for K1) based on its presence in the initial state, while preserving all other tracks. This follows the core logic from the `button-toggle-inspection-pair-track` skill.

## Retrieved Lessons
- The `button-toggle-inspection-pair-track` skill establishes that pressing a button toggles the track between its assigned pair: remove if present, add if absent.
- Trajectory H01 and H04 confirm that K1 toggles AB directly, removing it when present and adding it when absent.
- Initial state analysis from H01 shows that AB's presence determines the toggle outcome.

## Execution Checklist
1. Identify the button's assigned pair (K1 → AB)
2. Check if AB exists in the initial track list
3. Toggle AB's presence: remove if present, add if absent
4. Maintain all other tracks unchanged

## Cautions
- Button effects depend on pre-press connectivity state; same action can have different effects in different states
- Ensure no other tracks are modified except the inspection pair's track
- Anomalies (e.g., K2 adding AC instead of CD) are noted but do not invalidate the core toggle rule

Current observations and environment feedback always override this skill.