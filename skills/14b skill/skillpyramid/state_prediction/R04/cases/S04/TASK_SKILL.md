# Button Press Track Modification Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by evaluating the pre-press relationship (direct, indirect, disconnected) of the assigned inspection pair and applying a rule-based edit.

## Possible Strategies
1. **Classify the pre-press relationship** of the inspection pair (direct, indirect, disconnected).
2. **Apply rule-based edits** based on the button and relationship:
   - For K2 (CD), if the relationship is *direct* (CD exists), remove CD.
   - For K2 (CD), if the relationship is *disconnected* (CD does not exist), add CD.
   - For K2 (CD), if the relationship is *indirect* (C-D connected via other stations), remove a track from the indirect path (e.g., BD).

## Retrieved Lessons
- **button-action-relationship-based-abstract-pattern**: Provides a generalized framework for determining track modifications based on inspection pair relationships.
- **state-prediction-r04-h10**: Confirms that K2 adds CD when the relationship is disconnected and removes CD when the relationship is direct.
- **state-prediction-r04-h19**: Demonstrates that K2 removes AB when the relationship is direct, but this may be context-specific.

## Execution Checklist
1. **Identify the inspection pair** based on the button press (K2 → CD).
2. **Classify the pre-press relationship**:
   - **Direct**: CD is present in the current tracks.
   - **Indirect**: CD is not present, but C and D are connected via other stations.
   - **Disconnected**: No path exists between C and D.
3. **Apply the rule-based edit**:
   - For K2 with a **direct** relationship (CD exists), remove CD.
   - For K2 with a **disconnected** relationship (CD does not exist), add CD.
   - For K2 with an **indirect** relationship, remove a track from the indirect path (e.g., BD).

## Cautions
- The rule for K2 when the relationship is direct (remove CD) is supported by multiple trajectories, but some skills suggest context-specific edits (e.g., removing AB).
- The choice of which track to remove in indirect cases (e.g., BD) may vary depending on the current track configuration.
- Always verify that the pre-press relationship matches the observed state before applying the rule.

Current observations and environment feedback always override this skill.