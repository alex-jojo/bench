# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing button K3 (BE) by determining the pre-press relationship of the station pair BE and applying the corresponding edit.

## Possible Strategies
1. **Classify the pre-press relationship** of BE (direct/indirect/disconnected) based on existing tracks.
2. **Apply the button's edit** (remove BE if direct, add BE if disconnected).
3. **Output the resulting track map** after the edit.

## Retrieved Lessons
- **Direct Relationship**: If BE is directly connected (track BE present), the edit is to **remove** BE.
- **Disconnected Relationship**: If BE is disconnected (no direct track and no indirect path), the edit is to **add** BE.
- **Consistency Check**: The same button and relationship always select the same edit, but the action may depend on the current state.

## Execution Checklist
1. **Check existing tracks**: BE is present in the initial map (AB, AC, AE, BC, BD, BE, CD).
2. **Classify BE's relationship**: Since BE is directly connected (track present), the relationship is **direct**.
3. **Apply the edit**: Remove track BE.
4. **Update the track map**: Remove BE from the list of tracks.

## Cautions
- **Button Actions Depend on State**: The edit for K3 is determined by the pre-press relationship. If BE is direct, remove it; if disconnected, add it.
- **Track Presence/Absence**: Verify the presence of BE before applying the edit to avoid unintended changes.
- **Environment Feedback**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.