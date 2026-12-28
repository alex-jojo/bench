# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by analyzing the pre-press relationship of the inspection pair AB and applying the corresponding track edit.

## Possible Strategies
1. Determine the pre-press relationship of AB (direct/indirect/disconnected) based on the current track map.
2. Apply the edit (add/remove) for K1 based on the relationship.
3. Generate the final track map state after the edit.

## Retrieved Lessons
- **state-prediction-r12-h10**: K1 (AB) removes the track AB if the relationship is direct.
- **state-prediction-r12-h08**: K1 (AB) removes the track AB when the relationship is direct.
- **state-prediction-r12-h16**: Edits must follow relationship-based logic (direct → remove, indirect → add).

## Execution Checklist
1. **Check current track map**: Confirm AB is present (direct relationship).
2. **Apply K1 edit**: Remove track AB.
3. **Generate final track map**: Remove AB from the current tracks.

## Cautions
- Assumes the same button and relationship always select the same edit.
- Valid only for the given inspection pairs and initial track configuration.
- Current observations and environment feedback always override this skill.