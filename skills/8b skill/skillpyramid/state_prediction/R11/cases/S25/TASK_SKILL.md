# Predict Track State After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the connectivity classification (direct/indirect/disconnected) for station pair BE after pressing K3, considering track toggling effects and initial empty track state.

## Possible Strategies
1. Confirm initial track state is empty (no tracks present)
2. Apply K3 button press to toggle BE track (add since it's absent)
3. Analyze resulting connectivity between B and E

## Retrieved Lessons
- **state-prediction-r11-h15**: K3 toggles BE track. If disconnected (no track), pressing K3 adds it, making relationship direct.
- **state-prediction-r11-h08**: Only inspection_pair track (BE) is modified. No other tracks exist initially.
- **state-prediction-r11-h18**: Connectivity classification depends on direct track presence. No indirect routes exist with empty track state.

## Execution Checklist
- **Initial State Check**: Confirm no tracks exist (current tracks: [])
- **Track Toggle**: Apply K3 press to add BE track
- **Connectivity Analysis**: 
  - BE track is present → direct connection
  - No other tracks → no indirect routes
  - No route exists without BE track → disconnected before press

## Cautions
- Assumes initial empty track state (no tracks present)
- Depends on inspection_pairs mapping (K3 → BE)
- Ignores potential indirect routes from other tracks (none exist initially)

Current observations and environment feedback always override this skill.