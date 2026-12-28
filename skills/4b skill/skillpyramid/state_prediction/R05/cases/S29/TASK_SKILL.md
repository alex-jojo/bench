# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 on the AB station pair, considering the pre-press relationship and the effect of the button press.

## Possible Strategies
1. Analyze the current track set to determine the pre-press relationship (direct, indirect, or disconnected) for the inspection pair AB.
2. Apply the rule for the identified relationship to determine whether to add or remove a track.
3. Modify the track set according to the rule and output the final state.

## Retrieved Lessons
- **K1 (AB) and Indirect Relationship**: When the inspection pair is indirectly connected (no direct track but connected via other stations), the edit is to add a track between the pair.
- **Track Modifications**: The button press modifies the track set by adding or removing a specific track based on the pre-press relationship.
- **Current Tracks**: The initial track set is AC, AD, BC, BD, DE.

## Execution Checklist
1. **Classify Pre-Press Relationship**: 
   - Check if a direct track (AB) exists. It does not.
   - Check if stations are indirectly connected via other stations (C or D). Yes, A is connected to C/D, and B is connected to C/D.
   - Relationship: **Indirect**.

2. **Determine Edit Action**:
   - For an **indirect** relationship, the edit is to **add** a track between AB.

3. **Apply Edit**:
   - Add track AB to the current track set.

## Cautions
- The same button and relationship always select the same edit, but the effect (add/remove) depends on the pre-press state.
- Verify track existence before modification to avoid unintended changes.
- The final track map must include all tracks from the initial set plus the modified track.

Current observations and environment feedback always override this skill.