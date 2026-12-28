# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on the pre-press relationship of the inspection pair BE and the rule that the same button and relationship always select the same edit.

## Possible Strategies
1. Determine the pre-press relationship of BE (direct/indirect/disconnected) based on the initial track map.
2. Apply the edit (add/remove) for K3 based on the relationship.
3. Generate the final track map after the edit.

## Retrieved Lessons
- **Direct Relationship (BE):** When BE is directly connected (track exists), the edit is to **remove** the track BE.
- **Indirect Relationship (BE):** When BE is indirectly connected (no direct track but connected via other stations), the edit is to **add** the direct track BE.
- **Disconnected Relationship (BE):** When BE is disconnected (no connection), the edit is to **add** the direct track BE.

## Execution Checklist
- **Step 1:** Check if BE is present in the initial track map. If present, the relationship is **direct**.
- **Step 2:** Apply the edit: remove BE if the relationship is direct.
- **Step 3:** Generate the final track map by removing BE from the initial tracks.

## Cautions
- Ensure the edit is applied only to the inspection pair's track (BE).
- Verify that the relationship is correctly classified before applying the edit.
- The initial observation confirms BE is present, so the relationship is direct, and the edit is to remove BE.