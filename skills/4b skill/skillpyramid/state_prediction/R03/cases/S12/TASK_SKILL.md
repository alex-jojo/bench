# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, identifying whether the edit action is to add or remove the track between stations C and D, and classify the pre-press relationship (direct/indirect/disconnected) for CD.

## Possible Strategies
1. **Determine the edit action for K2 (CD)**: Based on the current track state and observed trajectory patterns, decide whether the action is to add or remove the track between C and D.
2. **Classify the pre-press relationship for CD**: Check if stations C and D are directly connected (track exists), indirectly connected (connected via other stations), or disconnected (no route exists).
3. **Apply the edit**: Modify the track map according to the determined action.

## Retrieved Lessons
- **K2 (CD) edit action**: Based on trajectory H04 and H13, pressing K2 (CD) removes the track CD if it is present (direct relationship). This aligns with the rule that the same button and relationship always select the same edit.
- **Pre-press relationship for CD**: In the initial state, CD is directly connected (track exists), so the relationship is **direct**.
- **Trajectory consistency**: Trajectory H05 shows that pressing K2 (CD) removes CD in step 2, confirming the action is to remove the track.

## Execution Checklist
- **Check current tracks**: CD is present in the initial state.
- **Classify relationship**: Since CD is directly connected, the relationship is **direct**.
- **Determine edit action**: Based on trajectory evidence, the action is to **remove** the track CD.
- **Apply edit**: Remove CD from the track map.

## Cautions
- **Button action consistency**: The same button (K2) always selects the same edit based on the pre-press relationship. If CD is present (direct), the action is to remove it.
- **Track state dependency**: The edit action depends on the current state of the track map. If CD is absent but stations are indirectly connected, the action may differ.
- **Verify with trajectory**: Trajectory steps (e.g., step 2) confirm that pressing K2 removes CD when it is present.

Current observations and environment feedback always override this skill.