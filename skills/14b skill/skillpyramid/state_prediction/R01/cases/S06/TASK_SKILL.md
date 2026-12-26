# Track Toggle Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD) by analyzing the pre-press relationship state of CD and applying the corresponding toggle rule.

## Possible Strategies
1. Analyze current track configuration to determine CD relationship state (direct/indirect/disconnected)
2. Apply rule-based toggle based on relationship state and button action
3. Generate updated track map with only the modified track

## Retrieved Lessons
- From state-prediction-r01-h07: When K2 is pressed and CD is in indirect state, the action is to add a track that connects to the inspection pair's indirect path (specifically AD in observed trajectories)
- From state-prediction-r01-h08: Indirect relationship handling for K2 requires adding a track that creates a direct connection between C and D or modifies an auxiliary track in the indirect path

## Execution Checklist
1. **Classify CD relationship state**:
   - Direct: CD track exists
   - Indirect: No CD track but connected via other stations (C-E-D or C-A-D)
   - Disconnected: No route between C and D

2. **Apply toggle rule for K2 (CD)**:
   - If **direct**: Remove CD track
   - If **disconnected**: Add CD track
   - If **indirect**: Add AD track (based on observed patterns in state-prediction-r01-h07)

3. **Preserve all other tracks** unchanged

## Cautions
- Relationship classification depends on full connectivity, not just direct tracks
- Rule table specifics may affect toggle direction (add/remove)
- Observed patterns suggest K2 adds AD for indirect CD relationships, but this should be validated against explicit rule tables when available

Current observations and environment feedback always override this skill.