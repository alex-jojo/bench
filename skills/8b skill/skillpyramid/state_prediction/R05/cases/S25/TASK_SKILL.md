# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3, determining the connectivity relationship between stations B and E before and after the button press.

## Possible Strategies
1. Identify the inspection pair for K3 (BE)
2. Determine pre-press track state (absent BE)
3. Apply K3's toggle effect (add BE if absent)
4. Analyze resulting connectivity (direct link between B and E)

## Retrieved Lessons
- **Button K3 (BE) Edit**: Toggles the BE track (state-prediction-r05-h10)
- **Pre-Press Relationship**: Disconnected when BE is absent (state-prediction-r05-h10)
- **Toggle Behavior**: Adds BE when absent, removes when present (state-prediction-r05-h07)
- **Connectivity Rules**: Direct connection exists when track is present (state-prediction-r05-h04)

## Execution Checklist
- Confirm initial tracks are empty (before state)
- Verify K3's inspection pair is BE
- Apply toggle effect: add BE track
- Check resulting connectivity: direct link between B and E

## Cautions
- Assumes no prior tracks unless specified
- Button effects are consistent with inspection pair
- No indirect connections exist in initial state

Current observations and environment feedback always override this skill.