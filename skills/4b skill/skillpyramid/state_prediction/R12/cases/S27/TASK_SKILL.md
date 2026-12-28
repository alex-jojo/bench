# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by analyzing the pre-press relationship of the inspection pair AB and applying the corresponding track edit.

## Possible Strategies
1. Determine the pre-press relationship of AB (direct/indirect/disconnected) based on current tracks.
2. Apply K1's edit rule (remove AB if direct, add/modify otherwise).
3. Compute the final track map after the edit.

## Retrieved Lessons
- **K1 (AB)**: When the relationship is **direct**, remove the track AB (state-prediction-r12-h10).
- **Track consistency**: Edits must target tracks directly or indirectly connected to the inspection pair (state-prediction-r12-h08).

## Execution Checklist
1. **Check current tracks**: AB is present in the initial state (AB, AC, AD, AE, BC, BD, BE, CD).
2. **Determine relationship**: AB is directly connected (track exists), so relationship is **direct**.
3. **Apply K1 edit**: Remove track AB.
4. **Compute final map**: Remove AB from the initial tracks.

## Cautions
- Button edits depend on pre-press relationships; verify track existence before modification.
- Ensure edits align with the goal state (e.g., achieving specific connectivity patterns).
- Current observations always override skill outputs.

Current observations and environment feedback always override this skill.