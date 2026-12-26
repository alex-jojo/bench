# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a button press that toggles the direct track between an inspection pair (AB for K1, CD for K2, BE for K3).

## Possible Strategies
1. Check if the inspection pair's direct track exists in the current map
2. Apply toggle operation (add if absent, remove if present)
3. Maintain all other tracks unchanged
4. Classify initial relationship state (direct/indirect/disconnected)

## Retrieved Lessons
- The `toggle-inspection-pair-track` skill provides the core mechanism of toggling tracks between inspection pairs
- State prediction requires maintaining all tracks except the inspection pair's direct connection
- Initial relationship classification depends on path existence (direct = track present, indirect = connected through other stations, disconnected = no path)

## Execution Checklist
1. Identify the inspection pair for the pressed button (K3 → BE)
2. Check if BE track exists in the current map (AB, AD, BC, BD, CE, DE → BE absent)
3. Determine initial relationship state:
   - B connected to D (BD) and D connected to E (DE) → indirect connection
4. Apply toggle operation: Add BE track (since it's absent)
5. Maintain all other tracks (AB, AD, BC, BD, CE, DE remain)
6. Final track map: AB, AD, BC, BD, CE, DE, BE

## Cautions
- The same action may have different effects based on initial state
- Must account for indirect connectivity through other stations
- Track toggling only affects the specific inspection pair track

Current observations and environment feedback always override this skill.