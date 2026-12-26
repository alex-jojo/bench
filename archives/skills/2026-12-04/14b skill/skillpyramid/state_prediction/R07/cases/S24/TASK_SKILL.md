# Predict Track Toggle After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration after a K3 button press, considering the BE inspection pair relationship

## Possible Strategies
1. Classify the current relationship between B and E
2. Apply the toggle operation for K3 based on the relationship:
   - If direct: Remove BE track
   - If indirect/disconnected: Add BE track
3. Compute the new track configuration after the toggle

## Retrieved Lessons
- From state-prediction-r07-h11: The primary rule is to toggle the track between the inspection pair (add if indirect/disconnected, remove if direct)
- From state-prediction-r07-h19: K3 toggles BE track (adds when disconnected, removes when direct)
- From state-prediction-r07-h08: When BE is directly connected, pressing K3 removes a track connected to B (confirmed to be BE itself in this case)

## Execution Checklist
1. Check current tracks for BE presence
2. If BE is present (direct connection):
   - Remove BE from the track list
3. If BE is absent (indirect/disconnected):
   - Add BE to the track list
4. Keep all other tracks unchanged

## Cautions
- The same action may have different effects in different states; verify the current relationship before applying the toggle
- Some historical data shows exceptions where K3 affects other tracks, but current evidence confirms BE is the primary target when the pair is direct
- Always check for direct connection first before applying the toggle rule

Current observations and environment feedback always override this skill.