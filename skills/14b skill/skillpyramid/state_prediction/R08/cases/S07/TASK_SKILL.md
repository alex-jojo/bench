# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a button press that toggles the inspection pair track based on pre-press connectivity

## Possible Strategies
1. Analyze initial track configuration
2. Classify inspection pair relationship (direct/indirect/disconnected)
3. Apply toggle operation based on relationship classification
4. Generate updated track list

## Retrieved Lessons
- The core logic of toggling inspection pair tracks is encapsulated in the `button-toggle-inspection-pair-track` skill
- Direct connection means the track exists between the pair
- Indirect connection means stations are connected through other stations
- Disconnected means no path exists between the pair
- Toggle operation: remove track if direct, add track if indirect/disconnected

## Execution Checklist
1. Check if BE track exists in current tracks (AC, AD, AE, BD, CE, DE)
   - BE is absent
2. Determine connectivity between B and E:
   - B connected to D (BD)
   - D connected to E (DE)
   - Path B-D-E exists → indirect connection
3. Apply toggle operation:
   - Indirect connection → add BE track
4. Maintain all other tracks unchanged

## Cautions
- Same button may have different effects in different initial states
- Indirect connectivity requires path analysis
- Toggle direction depends on pre-press relationship classification
- Anomalies (e.g., K2 adding AC instead of CD) are noted but do not invalidate core logic

Current observations and environment feedback always override this skill.