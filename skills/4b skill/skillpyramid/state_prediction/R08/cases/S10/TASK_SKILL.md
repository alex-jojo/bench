# Predict Track Map for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD inspection pair) by analyzing the pre-press relationship and applying the required track edit.

## Possible Strategies
1. Analyze the pre-press relationship of CD in the current track map.
2. Determine whether CD is direct, indirect, or disconnected.
3. Apply the corresponding track edit (add/remove) based on the relationship.
4. Generate the updated track map.

## Retrieved Lessons
- **state-prediction-r08-h06**: Use relationship-analyzer to determine the pre-press relationship for CD.
- **state-prediction-r08-h20**: Apply direct/indirect rules to decide whether to add or remove CD.
- **state-prediction-r08-h11**: Check pre-press track state for CD and apply the edit.

## Execution Checklist
1. **Check current track map**: Confirm if CD is present (not in the given tracks: AC, AE, BC, BD, BE, CE, DE).
2. **Determine relationship**:
   - If CD is present: direct (remove CD).
   - If CD is not present but C and D are connected via other stations (e.g., C-B-D or C-E-D): indirect (add CD).
   - If C and D are disconnected (no path): disconnected (add CD).
3. **Apply edit**:
   - For indirect/disconnected: add CD.
   - For direct: remove CD.
4. **Update track map**: Include all original tracks plus the edited track (CD if added).

## Cautions
- The same button (K2) and relationship (CD) always select the same edit.
- Ensure the track edit aligns with the pre-press relationship and the button's intended effect.
- The action space does not include explicit track manipulation commands, so the skill relies on logical inference based on the provided rules and track state.