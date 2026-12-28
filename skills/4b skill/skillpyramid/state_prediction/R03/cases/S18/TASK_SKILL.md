# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, identifying the pre-press relationship of the inspection pair AB and applying the correct edit (add/remove) based on the rules.

## Possible Strategies
1. Classify the pre-press relationship of AB (direct/indirect/disconnected) based on initial tracks.
2. Determine the edit action (add/remove) for K1 using the inspection pair and rules.
3. Apply the edit to the initial track map to generate the post-press state.

## Retrieved Lessons
- **K1 (AB) pre-press relationship**: Direct (AB is present in initial tracks).
- **K1 edit action**: Remove AB (as per rule table and trajectory evidence).
- **Track presence checks**: Verify AB's presence before applying the edit.

## Execution Checklist
1. **Check initial tracks**: AB is present (direct relationship).
2. **Determine edit action**: Remove AB (as per rule table and trajectory steps).
3. **Apply edit**: Remove AB from the initial track list.
4. **Verify post-press state**: Confirm AB is no longer present in the final track map.

## Cautions
- Ensure the edit action aligns with the pre-press relationship and inspection pair rules.
- Verify track presence in the initial state before applying changes.
- Current observations and environment feedback always override this skill.