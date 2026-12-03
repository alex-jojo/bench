# Track Relationship Predictor After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the relationship classification (direct/indirect/disconnected) between station pair BE after pressing K3, given an initially empty track map.

## Possible Strategies
1. Identify K3's assigned track (BE) from inspection_pairs
2. Determine current track state (absent) from empty initial observation
3. Calculate post-press track state (added BE)
4. Analyze connectivity between B and E with the added track
5. Classify relationship based on direct track presence

## Retrieved Lessons
- Pressing K3 toggles the BE track (state-prediction-r12-h12)
- Track additions create direct connections (state-prediction-r12-h01)
- Empty initial state means all tracks are absent (state-prediction-r12-h03)

## Execution Checklist
- Confirm K3 is assigned to BE (inspection_pairs)
- Verify initial tracks are empty (before: [])
- Calculate new track state: BE is added
- Check connectivity: B-E has direct track
- Classify as direct connection

## Cautions
- Assumes button effects are consistent with inspection_pairs
- Requires accurate initial observation of empty tracks
- No other tracks exist to create indirect paths

Current observations and environment feedback always override this skill.