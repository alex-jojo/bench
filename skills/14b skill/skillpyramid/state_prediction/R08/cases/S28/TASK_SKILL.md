# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after single button presses, based on inspection pair relationships

## Possible Strategies
1. Determine pre-press relationship between inspection pair (direct/indirect/disconnected)
2. Apply toggle logic: add track if absent (indirect/disconnected), remove if present (direct)
3. Generate updated track list with only the inspection pair's track modified

## Retrieved Lessons
- Toggle track between assigned pair based on pre-press state (state-prediction-r08-h18)
- Toggle based on connectivity status (button-toggle-inspection-pair-track)
- Relationship-based toggle logic (state-prediction-r08-h08)

## Execution Checklist
1. Check if inspection pair (CD for K2) has direct track in current state
2. If direct: Remove CD track
3. If indirect/disconnected: Add CD track
4. Keep all other tracks unchanged

## Cautions
- Relationship classification depends on full connectivity, not just direct tracks
- Same button may have different effects in different states
- Observed anomalies in some trajectories (e.g., K2 adding AC instead of CD) suggest potential exceptions

Current observations and environment feedback always override this skill.