# Predict Track Edit for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, focusing on the inspection pair BE and its pre-press relationship.

## Possible Strategies
1. **Analyze the pre-press relationship of BE**: Check if BE is directly connected, indirectly connected, or disconnected.
2. **Determine the edit action for K3**: Based on the relationship, decide whether to add or remove a track.
3. **Apply the edit to the track map**: Modify the track list according to the determined action.

## Retrieved Lessons
- **Relationship Classification**: If BE is directly connected (track exists), the action is to remove it. If disconnected, the action is to add it.
- **Consistent Edit Rule**: The same button and relationship always select the same edit (add or remove).

## Execution Checklist
- **Check current tracks**: Confirm if BE is present (direct) or absent (disconnected).
- **Determine edit action**: 
  - If BE is present (direct), remove BE.
  - If BE is absent (disconnected), add BE.
- **Apply edit**: Modify the track list by removing or adding BE as determined.

## Cautions
- **Ensure consistency**: The edit action must align with the inspection pair's relationship and the problem's rule that the same button/relationship always selects the same edit.
- **Verify trajectory**: If the trajectory shows conflicting edits (e.g., adding CE instead of BE), consider unresolved cases where the action may target unrelated tracks, but prioritize the rule-based approach unless evidence contradicts it.

Current observations and environment feedback always override this skill.