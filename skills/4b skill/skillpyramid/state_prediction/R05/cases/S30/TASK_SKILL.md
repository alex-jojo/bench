# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the pre-press relationship of the inspection pair BE.

## Possible Strategies
1. Determine the relationship (direct, indirect, disconnected) between stations B and E before the press.
2. Apply the edit for K3 based on the relationship:
   - If direct (track exists), remove the track.
   - If indirect (connected via other stations), add the track.
   - If disconnected (no route connects), add the track.

## Retrieved Lessons
- **state-prediction-r05-h03**: If the inspection pair is direct (track exists), the button removes the track.
- **state-prediction-r05-h08**: For K3 (BE), if the relationship is direct, the edit is to remove BE.
- **state-prediction-r05-h16**: The same button and relationship always select the same edit.

## Execution Checklist
1. **Check current tracks**: Verify if BE is present (direct), connected via other stations (indirect), or disconnected.
2. **Determine relationship**: 
   - Current tracks include BE → direct relationship.
3. **Apply edit**: Remove BE as per the rule for direct relationships.
4. **Update track map**: Remove BE from the current tracks.

## Cautions
- Ensure the edit strictly follows the inspection pair's relationship as per the problem's rules.
- If the edit targets a different track (e.g., CE instead of BE), it may indicate an unresolved case or exception, but the problem states the same button and relationship always select the same edit.
- Current observations and environment feedback always override this skill.