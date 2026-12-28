# Predict Track Map for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB) by analyzing the pre-press relationship and applying the corresponding track edit.

## Possible Strategies
1. Analyze the pre-press relationship of stations A and B.
2. Determine if the relationship is direct, indirect, or disconnected.
3. Apply the edit (add/remove) based on the relationship.
4. Update the track map accordingly.

## Retrieved Lessons
- **state-prediction-r08-h02**: Analyze inspection pair relationships and apply track edits via relationship-analyzer.
- **state-prediction-r08-h06**: Apply track edits based on direct/indirect/disconnected classification.
- **state-prediction-r08-h20**: Remove direct tracks when the relationship is direct.

## Execution Checklist
- **Identify relationship**: Check if AB is directly connected (present in before state).
- **Determine edit**: If direct, remove AB; if indirect, add AB; if disconnected, add AB.
- **Apply edit**: Remove AB from the current track map.
- **Output result**: List all tracks except AB.

## Cautions
- The same button (K1) and relationship (AB) always select the same edit (remove AB if direct).
- Current observations override the skill.
- No commands are generated due to empty action space.