# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map after pressing K2 button, based on CD relationship classification

## Possible Strategies
1. Analyze initial tracks for CD connectivity
2. Classify CD relationship (direct/indirect/disconnected)
3. Apply K2's edit rule for that relationship
4. Modify the track map accordingly

## Retrieved Lessons
- From state-prediction-r10-h13: When CD is indirectly connected (via E), K2 removes a track from the indirect path (e.g., DE)
- From state-prediction-r10-h05: K2 removes DE when CD is connected via E (indirect)
- From state-prediction-r10-h11: K2 removes CD if direct, removes BC if disconnected

## Execution Checklist
1. Verify initial tracks: AB, AC, AE, BD, CE, DE
2. Check CD relationship:
   - No direct CD track
   - C connected to E (CE), E connected to D (DE) → indirect connection
3. Apply K2 rule for indirect CD:
   - Remove track from indirect path (DE)
4. Final tracks: AB, AC, AE, BD, CE (DE removed)

## Cautions
- Rule consistency depends on explicit rule tables
- Some skills suggest adding tracks for K2 (h01), but strongest evidence points to removal
- Environment feedback always overrides this skill

Current observations and environment feedback always override this skill.