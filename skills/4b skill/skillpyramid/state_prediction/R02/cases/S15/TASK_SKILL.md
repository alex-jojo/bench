# Predict Track Edit for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, focusing on the pre-press relationship of stations BE and applying the corresponding edit.

## Possible Strategies
1. Analyze the current track map to determine the pre-press relationship of BE (direct, indirect, or disconnected).
2. Apply the edit (add or remove) based on the retrieved skill's rule for K3.
3. Update the track map accordingly.

## Retrieved Lessons
- **K3 (BE)**: If the pre-press relationship is **disconnected**, add BE. If **direct**, remove BE (as per state-prediction-r02-h15 and state-prediction-r02-h20).
- **Consistency**: The same button and relationship always select the same edit (e.g., K3 with disconnected → add BE; K3 with direct → remove BE).

## Execution Checklist
1. **Check current tracks**: BE is present in the initial map (AB, AD, AE, BC, BD, BE, CD).
2. **Determine relationship**: BE has a direct track (present), so the relationship is **direct**.
3. **Apply edit**: Remove BE as per the rule for direct relationships.
4. **Update track map**: Remove BE from the list of tracks.

## Cautions
- Ensure the retrieved skill's logic is applied consistently, even if it conflicts with initial observations.
- Verify that the edit targets only the inspection pair's track (BE) and not other tracks.
- Current observations and environment feedback always override this skill.