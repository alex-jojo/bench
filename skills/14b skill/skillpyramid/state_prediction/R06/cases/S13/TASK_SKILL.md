# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for button-press-induced track toggles in a rail network with five stations (A-E).

## Possible Strategies
1. Toggle the inspection pair's track based on current state (add if absent, remove if present)
2. Preserve all non-inspection-pair tracks
3. Classify the pair's relationship state before the press (direct/indirect/disconnected)

## Retrieved Lessons
- Button presses toggle the inspection pair's track (state-prediction-r06-h17)
- Same button relationship always selects the same edit (context)
- Non-inspection tracks remain unchanged during button presses (state-prediction-r06-h18)

## Execution Checklist
1. Check if the inspection pair's track exists in current map
2. Toggle the track's presence (add if absent, remove if present)
3. Maintain all other tracks unchanged
4. Classify the pair's relationship state before the press:
   - direct: track exists between stations
   - indirect: connected through other stations
   - disconnected: no route exists

## Cautions
- Same button may have different effects based on initial state
- Cannot assume track existence without explicit observation
- Some trajectories show inconsistent effects (e.g., K1 affecting CD instead of AB)
- Always verify current track configuration before applying toggle logic

Current observations and environment feedback always override this skill.