# Track Edit Prediction for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 when the BE inspection pair is in a direct state (track BE exists).

## Possible Strategies
Apply relationship-based rules for K3 button:
1. **Classify BE relationship**: Direct (track BE exists)
2. **Apply K3 rule for direct relationship**: Remove a track in the indirect path (BD in this case)
3. **Update track map**: Remove BD from the current tracks

## Retrieved Lessons
- From **state-prediction-r12-h12**: When BE is direct, K3 removes BD (evidenced in step 5 of trajectory H12)
- From **state-prediction-r12-h02**: K3 removes BD when BE is indirect (step 5 of H02), suggesting BD is a target for K3 edits
- From **state-prediction-r12-h10**: K3 removes BD when BE is indirectly connected (step 4 of H10)

## Execution Checklist
1. **Classify BE relationship**:
   - Check if BE track exists in current map (yes, in [AB, AC, AE, BC, BD, BE, CD])
   - Determine relationship: Direct (track BE exists)

2. **Apply K3 rule for direct BE**:
   - Target track: BD (based on consistent removal pattern in retrieved skills)
   - Operation: Remove BD from the track map

3. **Update track map**:
   - Remove BD from the list of tracks
   - Final tracks: [AB, AC, AE, BC, BE, CD]

## Cautions
- Rules may vary between states; must verify relationship classification first
- BD selection as target track is based on observed patterns but not explicitly defined in rules
- Ensure no other tracks are modified besides the target track (BD)

Current observations and environment feedback always override this skill.