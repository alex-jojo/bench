# Track Toggle Prediction for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE pair) and classify the BE relationship state before the press in a 5-station network.

## Possible Strategies
1. Check current track presence for BE pair
2. Classify BE relationship as direct/indirect/disconnected based on pre-press state
3. Toggle BE track (add if absent, remove if present)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r12-h03: K3 action should toggle BE track presence directly
- From state-prediction-r12-h02: K3 behavior may vary but should follow consistent toggle logic for its assigned pair
- From state-prediction-r12-h13: K3 action should only affect BE track, not unrelated tracks

## Execution Checklist
1. **Classify BE relationship before press**:
   - Check if BE track exists in current state (direct)
   - If not, check for indirect paths (B-C-E or B-D-E)
   - If no path exists, classify as disconnected

2. **Toggle BE track**:
   - If BE is absent, add it to the track list
   - If BE is present, remove it from the track list
   - Leave all other tracks unchanged

3. **Verify output**:
   - Confirm BE track presence is flipped
   - Ensure no other tracks were modified
   - Validate relationship classification matches pre-press state

## Cautions
- K3 action only affects BE track, not unrelated tracks (contrary to some earlier observations)
- Relationship classification must consider indirect paths through other stations
- Always verify that other tracks remain unchanged after K3 press

Current observations and environment feedback always override this skill.