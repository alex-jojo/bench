# Track Modification Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (which inspects CD pair) by analyzing the pre-press relationship between C and D.

## Possible Strategies
1. Classify the relationship between C and D as direct, indirect, or disconnected
2. Apply K2-specific modification rules based on this relationship
3. Update the track list accordingly while preserving all other tracks

## Retrieved Lessons
- From state-prediction-r04-h12: When CD is indirectly connected (via other stations), pressing K2 removes a track from the existing indirect path (e.g., BD)
- From state-prediction-r04-h19: K2 removes BD when CD is indirectly connected, adds CD when disconnected, and removes AB when CD is directly connected
- From state-prediction-r04-h11: K2 removes BD when CD is indirectly connected (via B-D path)

## Execution Checklist
1. Check current tracks for direct CD connection (none present)
2. Verify indirect connection path: C-B-D exists (tracks BC and BD)
3. Apply rule: When CD is indirectly connected, remove BD from the track list
4. Maintain all other tracks (AC, AE, BC, BE, CE, DE)

## Cautions
- This rule assumes the indirect path uses B as an intermediary (BC + BD)
- If CD were connected via a different path (e.g., C-E-D), the removed track might differ
- No rule applies if CD is already directly connected

Current observations and environment feedback always override this skill.