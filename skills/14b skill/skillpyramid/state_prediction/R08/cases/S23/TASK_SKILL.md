# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map configuration after a single button press, specifically for state prediction tasks involving inspection pairs.

## Possible Strategies
Toggle the track between the button's assigned pair based on pre-press connectivity state:
1. Classify the relationship between the inspection pair stations (direct/indirect/disconnected)
2. Remove the track if it exists (direct connection)
3. Add the track if it doesn't exist (indirect/disconnected)
4. Leave all other tracks unchanged

## Retrieved Lessons
- "button-toggle-inspection-pair-track" confirms the core rule of toggling based on pre-press connectivity
- "state-prediction-r08-h18" validates the mechanics for inspection pair tracks
- "state-prediction-r08-h01" emphasizes maintaining other tracks when modifying specific pairs

## Execution Checklist
1. Check if AB track exists in the current map (direct connection)
2. If AB is present, remove it (direct → disconnected)
3. If AB is absent, add it (indirect/disconnected → direct)
4. Keep all other tracks unchanged

## Cautions
- Button effect depends on pre-press state; same button may have different effects in different initial configurations
- Anomalies like unintended track modifications (e.g., adding unrelated tracks) have been observed in some cases but are not part of the core toggle logic
- Always verify the initial track configuration before applying the toggle

Current observations and environment feedback always override this skill.