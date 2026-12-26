# Track Map Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 button once, based on initial state and inspection pair relationship classification

## Possible Strategies
1. Classify AB relationship in initial state (direct/indirect/disconnected)
2. Apply K1's rule for direct relationships (remove AB track)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r05-h05: K1 removes AB when AB is direct (confirmed in multiple trajectories)
- From button-action-relationship-toggle: Direct relationships trigger track removal for K1
- From state-prediction-r05-h19: K1 toggles AB track based on pre-press relationship

## Execution Checklist
1. Verify initial tracks: AB, AC, AD, AE, BD
2. Classify AB relationship: Direct (track exists)
3. Apply K1 rule for direct relationship: Remove AB track
4. Maintain all other tracks (AC, AD, AE, BD) unchanged

## Cautions
- Only applies when AB is directly connected (track exists)
- Does not account for potential exceptions observed in some trajectories
- Assumes no additional context-dependent rules are active

Current observations and environment feedback always override this skill.