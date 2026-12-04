# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after a single button press by toggling the inspection pair's track based on pre-press connectivity (direct/indirect/disconnected)

## Possible Strategies
1. Identify the inspection pair from the button action (K3 → BE)
2. Analyze pre-press connectivity between the pair (direct, indirect, or disconnected)
3. Toggle the track state between the pair (add if disconnected/indirect, remove if direct)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- The core rule is to toggle the inspection pair's track based on their pre-press connectivity state (button-toggle-inspection-pair-track)
- Direct connection means the track exists between the pair
- Indirect connection means stations are connected through other tracks
- Disconnected means no path exists between the pair
- Same button may have different effects depending on initial state

## Execution Checklist
1. Identify the button action (K3) and its assigned inspection pair (BE)
2. Check if BE track exists in the current tracks (AB, AD, BC, BD, CE, DE) → BE is absent
3. Check connectivity between B and E:
   - Direct: No BE track
   - Indirect: B connected to D (BD), D connected to E (DE) → Path B-D-E exists
   - Disconnected: No path exists (not the case here)
4. Since BE is indirect (connected through other stations), add the BE track
5. Maintain all other tracks (AB, AD, BC, BD, CE, DE) unchanged

## Cautions
- Same button may have different effects depending on initial state
- Verify pre-press relationship before determining toggle action
- Anomalies (e.g., adding unrelated tracks) may occur but are not part of the core rule
- Ensure only the inspection pair's track is modified

Current observations and environment feedback always override this skill.