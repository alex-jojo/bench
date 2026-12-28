# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) by determining the pre-press relationship of the inspection pair and applying the corresponding edit.

## Possible Strategies
1. **Identify the pre-press relationship** of the inspection pair BE:
   - Check if BE is directly connected (present in the before state).
   - Determine if BE is indirectly connected (via other tracks) or disconnected.
2. **Apply the edit** based on the relationship:
   - If direct: remove the track BE.
   - If indirect or disconnected: add the track BE.
3. **Generate the final track map** by applying the edit to the before state.

## Retrieved Lessons
- **state-prediction-r09-h17**: K3 adds BE when disconnected, removes BE when direct.
- **state-prediction-r09-h06**: The edit for K3 depends on the pre-press relationship (direct, indirect, or disconnected).
- **state-prediction-r09-h02**: The relationship is determined by the presence of the track in the before state.

## Execution Checklist
1. **Check the before state** for the presence of BE:
   - If BE is present, the relationship is **direct**.
   - If BE is absent, check for indirect connections (e.g., B-D-A-C-E) to determine if it's **indirect** or **disconnected**.
2. **Apply the edit**:
   - If **direct**: Remove BE.
   - If **indirect** or **disconnected**: Add BE.
3. **Generate the final track map** by removing or adding BE as determined.

## Cautions
- The same button may have context-dependent effects; verify the pre-press relationship before applying the edit.
- The initial observation may include BE, so ensure the relationship is correctly identified.
- If the before state includes BE, the edit is to remove it, resulting in BE being absent in the after state.