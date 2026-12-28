# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict track map changes after pressing K2 by analyzing the pre-press relationship of the inspection pair CD and applying the corresponding track edit.

## Possible Strategies
1. Classify the relationship between stations C and D before the press.
2. Determine the edit action (add/remove track) based on the relationship.
3. Apply the edit to the current track map.

## Retrieved Lessons
- **state-prediction-r08-h06**: Use relationship-analyzer to determine track edits for inspection pairs.
- **state-prediction-r08-h20**: Classify relationships as direct, indirect, or disconnected to decide edits.
- **state-prediction-r08-h09**: Apply edits based on pre-press relationships for K3 (BE), though adapted for K2 (CD).

## Execution Checklist
1. **Classify relationship for CD**: 
   - Current tracks: AB, AC, BC, BD, CE, DE.
   - C is connected to A, B, E; D is connected to B, E.
   - No direct track between C and D, but they are connected via B → **indirect**.
2. **Determine edit action**:
   - For indirect relationships: Add the track if it doesn't exist.
   - CD does not exist in current tracks → **add CD**.
3. **Apply edit**:
   - Add track CD to the current map.

## Cautions
- The same button and relationship always select the same edit.
- Verify the pre-press relationship before applying the edit.
- Ensure the edit aligns with the inspection pair's rules and the current track state.

Current observations and environment feedback always override this skill.