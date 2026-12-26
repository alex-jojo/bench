# Track Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE inspection pair) based on the pre-press relationship classification

## Possible Strategies
1. Classify BE relationship state (direct/indirect/disconnected) using current tracks
2. Apply rule-based edit based on K3's action for that relationship state
3. Update track list with the applied edit

## Retrieved Lessons
- From state-prediction-r08-h13: K3 (BE) when indirect adds CD
- From state-prediction-r08-h08: K3 (BE) when indirect adds CD
- From state-prediction-r08-h15: K3 adds CD when BE is indirectly connected

## Execution Checklist
1. Check current tracks for direct BE connection (none present)
2. Verify indirect path existence (B-C-E path exists through BC and CE)
3. Apply rule: When BE is indirect, add CD track
4. Update track list by adding CD

## Cautions
- Relationship classification must be accurate (verify paths carefully)
- Rule applies only when BE is indirectly connected (not disconnected)
- Ensure CD is not already present in the track list before adding

Current observations and environment feedback always override this skill.