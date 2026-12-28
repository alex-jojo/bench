# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, focusing on the inspection pair BE and its pre-press relationship.

## Possible Strategies
1. **Classify the pre-press relationship of BE**: Determine if BE is direct, indirect, or disconnected based on initial tracks.
2. **Apply the edit for K3**: Based on the relationship, decide whether to add or remove the track BE.
3. **Generate the post-press track map**: Remove or add BE as per the edit and list the resulting tracks.

## Retrieved Lessons
- **Direct Relationship**: If BE is present (direct), the edit is to remove BE.
- **Indirect Relationship**: If BE is connected via other tracks (indirect), the edit is to add BE.
- **Disconnected Relationship**: If BE is not connected (disconnected), the edit is to add BE.

## Execution Checklist
1. **Check initial tracks**: Confirm BE is present in the initial map.
2. **Classify relationship**: BE is present → direct relationship.
3. **Apply edit**: Remove BE (direct → disconnected).
4. **Generate post-press map**: Remove BE from initial tracks.

## Cautions
- Ensure the edit strictly follows the pre-press relationship classification.
- Verify that the same button (K3) and relationship (direct) always apply the same edit (remove BE).
- Current observations and environment feedback always override this skill.