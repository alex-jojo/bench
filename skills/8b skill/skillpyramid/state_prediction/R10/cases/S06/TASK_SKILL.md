# Button Press State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing a button by analyzing the pre-press relationship of its inspection pair and applying the corresponding track toggle operation.

## Possible Strategies
1. Classify the pre-press relationship of the inspection pair (CD for K2) as direct, indirect, or disconnected.
2. Apply the button's track toggle operation based on the classification.
3. Update the track map and evaluate post-press connectivity.

## Retrieved Lessons
- **track-toggle-via-inspection-pairs**: Toggles tracks based on pre-press relationship classification (direct/disconnected).
- **state-prediction-r10-h08**: Button K2 (CD) toggles the track CD if it is direct (remove) or disconnected (add).
- **track-toggle-r10-h04**: Pre-press relationship determines whether to add or remove the inspection pair track.

## Execution Checklist
1. **Classify CD's pre-press relationship**:
   - Check if CD has a direct track: **No** (CD not in current tracks: AB, AC, AE, BD, CE, DE).
   - Check for indirect path: **Yes** (C-E-D via CE and DE).
   - **Classification**: Indirect (no direct track, but connected through E).
2. **Determine K2's edit**:
   - Since CD is not directly present (disconnected), **add CD** per toggle rules.
3. **Update track map**:
   - Add CD to current tracks: AB, AC, AE, BD, CE, DE, CD.

## Cautions
- Button effects depend on dynamic state (may add/remove tracks).
- Connectivity changes could affect multiple station pairs.
- Requires accurate pre-press relationship classification (indirect relationships are valid but may not trigger explicit toggle rules).

Current observations and environment feedback always override this skill.