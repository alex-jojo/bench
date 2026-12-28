# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 by analyzing the pre-press relationship of the inspection pair AB and applying the corresponding track edit.

## Possible Strategies
1. Analyze the pre-press relationship of AB (direct/indirect/disconnected) using the relationship-analyzer.
2. Apply the edit (add/remove) for K1 based on the relationship classification.
3. Update the track map by modifying the AB track as per the edit rule.

## Retrieved Lessons
- **state-prediction-r08-h02**: Use relationship-analyzer to determine the pre-press relationship for inspection pair AB.
- **state-prediction-r08-h06**: Apply track edits (add/remove) based on relationship classification.
- **state-prediction-r08-h20**: Classify AB as direct since it exists in the pre-press track map.

## Execution Checklist
1. **Check pre-press relationship for AB**:
   - AB is present in the current track map (AB, AC, AD, AE, BC, BD, BE, CE, DE).
   - Relationship is **direct** (track exists between A and B).
2. **Determine K1 edit action**:
   - For direct relationships, the edit is to **remove** the track AB.
3. **Apply the edit**:
   - Remove track AB from the current track map.
4. **Verify the post-press state**:
   - Confirm AB is no longer in the track map.
   - Ensure all other tracks remain unchanged.

## Cautions
- The same button (K1) and relationship (direct for AB) always select the same edit (remove AB).
- Do not alter tracks outside the inspection pair unless explicitly required by the relationship classification.
- Current observations and environment feedback always override this skill.