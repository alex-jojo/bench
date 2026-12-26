# Track Modification Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (AB inspection pair) based on pre-press relationship state and rule-based editing logic

## Possible Strategies
1. Determine pre-press relationship between A and B
2. Apply K1 rule: remove AE track when AB is direct
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r06-h16: When K1 is pressed and AB is direct, AE track is removed (observed in H03 and H15 trajectories)
- From state-prediction-r06-h03: Direct relationship between inspection pair stations triggers removal of a connected track (AE in this case)
- From state-prediction-r06-h13: K1 action modifies tracks connected to inspection pair stations (A and B)

## Execution Checklist
1. Check current track map: AB, AC, AD, AE, BD
2. Determine A-B relationship: Direct (AB track exists)
3. Apply K1 rule for direct relationship: Remove AE track
4. Maintain all other tracks (AB, AC, AD, BD)

## Cautions
- Rule applies specifically to K1 button and AB inspection pair
- AE track removal is based on observed patterns but may vary in different states
- Always verify relationship classification before applying rule

Current observations and environment feedback always override this skill.