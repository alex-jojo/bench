# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) by determining the pre-press relationship of the inspection pair and applying the button's edit.

## Possible Strategies
1. Assess the pre-press relationship of BE (direct/indirect/disconnected) using the current track map.
2. Apply the button's edit (add/remove) to the inspection pair's track based on the relationship.
3. Generate the post-press track map by updating the existing tracks.

## Retrieved Lessons
- **state-prediction-r09-h05**: K3 adds BE when disconnected. The pre-press relationship for BE is disconnected.
- **state-prediction-r09-h06**: Button edits depend on the state; if BE is disconnected, add BE.
- **state-prediction-r09-h10**: Button actions vary with connectivity; K3 adds BE when disconnected.

## Execution Checklist
1. **Check pre-press relationship of BE**:
   - Current tracks: AB, AC, AD, AE, BC, CE, DE.
   - BE is not present.
   - B is connected to A and C; E is connected to A, C, D.
   - B and E are indirectly connected via A or C.
   - **Relationship**: Indirect (not disconnected).

2. **Apply K3's edit**:
   - If the relationship is **disconnected**, add BE.
   - If the relationship is **indirect**, add BE (as per retrieved skill).
   - **Edit**: Add BE.

3. **Generate post-press track map**:
   - Add BE to the existing tracks.
   - Final tracks: AB, AC, AD, AE, BC, BE, CE, DE.

## Cautions
- Button effects may conflict with stated rules; verify track presence before edits.
- The pre-press relationship may vary based on the current state, requiring careful analysis.
- Inconsistent behavior in some retrieved skills (e.g., removal of unrelated tracks) may require further verification.

Current observations and environment feedback always override this skill.