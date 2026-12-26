# Track Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 once, considering the pre-press relationship between A and B.

## Possible Strategies
1. Classify AB relationship state (direct/indirect/disconnected) using initial tracks
2. Apply rule-based edit based on button (K1) and relationship state
3. Modify track map while preserving all other tracks

## Retrieved Lessons
- From state-prediction-r08-h13: K1 (AB) adds AB when relationship is indirect
- From state-prediction-r08-h19: K1 removes a track connected to A/B when relationship is direct (observed removal of BC in H19 step 1)
- From state-prediction-r08-h08: K1 adds CE when AB is disconnected

## Execution Checklist
1. Verify AB is directly connected (track AB exists) in initial state
2. Identify K1's edit operation for direct AB relationship (remove track connected to A/B)
3. Remove BC from track list (based on H19 pattern)
4. Preserve all other tracks (AC, AD, AE, BD, BE, CE, DE)

## Cautions
- No explicit rules exist for K1 when AB is direct - using pattern from H19
- Relationship classification depends on exact track presence
- Edit operations may vary between states even for same button/relationship
- Must account for undirected track representation (AB = BA)

Current observations and environment feedback always override this skill.