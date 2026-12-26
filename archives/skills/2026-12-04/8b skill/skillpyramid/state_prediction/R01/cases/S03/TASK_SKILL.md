# Predict Track Relationship Before Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the relationship (direct, indirect, disconnected) between the station pair assigned to the pressed button before the toggle action, using the current track configuration.

## Possible Strategies
1. **Check Direct Track**: Verify if the track specified in the inspection pair (e.g., AB for K1) exists in the current state.
2. **Analyze Indirect Paths**: If the direct track is absent, check for alternative routes through other stations.
3. **Classify Connectivity**: Based on track presence and connectivity, classify the relationship as direct, indirect, or disconnected.

## Retrieved Lessons
- **state-prediction-r01-h03**: Confirms that K1 (AB) is indirectly connected via station C (A–C–B) in the initial state.
- **state-prediction-r01-h13**: Validates that K1 toggles the AB track, but the classification depends on pre-press connectivity.
- **state-prediction-r01-h04**: Emphasizes that button presses only modify the inspection pair track, preserving other tracks.

## Execution Checklist
1. **Verify Current Tracks**: Confirm the presence of AC, AD, AE, BC, BD, CD, DE.
2. **Check AB Track**: Determine if AB exists (it does not in the initial state).
3. **Identify Indirect Path**: Confirm connectivity through station C (A–C–B).
4. **Classify Relationship**: Label AB as **indirect** since no direct track exists but a path exists via C.

## Cautions
- Ensure no other indirect paths (e.g., A–D–B) are overlooked, but in this case, the shortest path is A–C–B.
- The button press will toggle AB, but the classification before the press is critical for predicting post-press connectivity.
- Do not assume changes to tracks outside the inspection pair (e.g., CD or BE).

Current observations and environment feedback always override this skill.