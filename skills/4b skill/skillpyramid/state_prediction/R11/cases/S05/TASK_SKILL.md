# Predict Track Edit for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3, considering the pre-press relationship of the inspection pair BE and applying the consistent edit rule.

## Possible Strategies
1. Analyze the pre-press relationship of BE (direct, indirect, or disconnected).
2. Apply the edit (add/remove a track) based on the retrieved skill's consistent pattern for K3.
3. Generate the post-press track map by modifying the initial state accordingly.

## Retrieved Lessons
- **K3 (BE) relationship**: The pre-press relationship is **indirect** (BE is disconnected but connected via other tracks like CE and AE).
- **Edit rule**: Pressing K3 removes a track connected to the second station in the pair (E). In the initial state, CE is present, so it is removed.
- **Consistency**: The same button and relationship always select the same edit, even if the trajectory shows varying actions in different steps.

## Execution Checklist
- **Step 1**: Confirm BE is not present in the initial state (tracks: AB, AC, AD, AE, BC, CE, DE).
- **Step 2**: Determine the relationship of BE as **indirect** (no direct track, but connected via CE and AE).
- **Step 3**: Apply the edit to remove a track connected to E (CE is present, so it is removed).
- **Step 4**: Output the updated track map after the edit.

## Cautions
- Ensure the retrieved skill's rule is applied consistently, even if initial analysis suggests a different relationship.
- The edit may target tracks connected to the second station in the pair (E), not necessarily BE itself.
- The trajectory may show varying edits for K3 in different steps, but the rule must be applied based on the pre-press state.

Current observations and environment feedback always override this skill.