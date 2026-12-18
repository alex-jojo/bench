# Track State Prediction Before Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the connectivity state (direct/indirect/disconnected) of an inspection pair before pressing a button, given the current track configuration and button assignment.

## Possible Strategies
1. Identify the inspection pair associated with the button (K3 → BE)
2. Check if the direct track between the pair exists in the current tracks
3. If the direct track exists, classify as "direct"
4. If not, check for indirect connections through other stations
5. If no route exists, classify as "disconnected"

## Retrieved Lessons
- **state-prediction-r05-h12**: Buttons toggle the track between their inspection pair. K3 (BE) will remove BE if it exists.
- **state-prediction-r05-h05**: Direct connection exists if the inspection pair's track is present. BE is in the current tracks.
- **state-prediction-r05-h08**: Button effects are limited to the inspection pair's track. K3 will only modify BE.

## Execution Checklist
1. **Verify inspection pair**: K3 → BE
2. **Check current tracks**: BE is present in ["AB", "AC", "AE", "BC", "BD", "BE", "CD", "CE", "DE"]
3. **Classify relationship**: 
   - Direct track exists (BE is present)
   - Additional routes (like B-C-E) do not change the direct classification
4. **Confirm pre-press state**: Relationship is "direct" before pressing K3

## Cautions
- Assumes the button only affects the inspection pair's track (BE)
- Does not account for potential indirect effects from other buttons
- Current observation must be accurate for correct classification

Current observations and environment feedback always override this skill.