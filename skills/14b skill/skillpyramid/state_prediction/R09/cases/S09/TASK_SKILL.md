# Track Toggle Prediction for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE pair) by toggling the BE track based on its pre-press connectivity status.

## Possible Strategies
1. Determine BE pair's pre-press relationship (direct/indirect/disconnected)
2. Apply toggle logic: remove track if direct, add track if indirect/disconnected
3. Generate final track list by modifying only the BE pair's track status

## Retrieved Lessons
- From "button-press-track-toggle-based-on-relationship": Button presses toggle the assigned pair's track based on their pre-press connectivity status (remove if direct, add if indirect/disconnected)
- From "state-prediction-r09-h10": Button press effects depend on inspection pair's relationship classification (direct → remove, indirect/disconnected → add)

## Execution Checklist
1. Analyze initial track configuration for BE connectivity:
   - Check if BE track exists (direct)
   - If not, check for indirect paths (B-C-E or B-D-E)
   - If no path exists, classify as disconnected
2. Apply toggle logic:
   - If direct: Remove BE track
   - If indirect/disconnected: Add BE track
3. Generate complete track list post-modification:
   - Keep all original tracks
   - Add or remove BE track based on step 2

## Cautions
- Button behavior depends on pre-press relationship type; same action may have different effects across states
- Some trajectories show exceptions where non-assigned tracks are modified (e.g., BD instead of CD), but these are untested and not generalizable
- Always verify connectivity status before applying toggle logic

Current observations and environment feedback always override this skill.