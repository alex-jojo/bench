# Track Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 button once, based on the pre-press relationship between stations A and B.

## Possible Strategies
1. Classify AB relationship as direct/indirect/disconnected
2. Apply rule-based edit for K1+relationship
3. Preserve all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r10-h13: When K1 is pressed and AB is indirect, BD is added
- From state-prediction-r10-h08: When AB is direct, K1 removes a track incident to A (e.g., AE)
- From state-prediction-r10-h11: Direct AB relationship triggers removal of connected tracks (AE in examples)

## Execution Checklist
1. Check current tracks: AB, AD, AE, BC, BD, BE, CE
2. Classify AB relationship:
   - Direct (track AB exists)
3. Apply K1 rule for direct relationship:
   - Remove a track connected to A or B (AE in observed examples)
4. Maintain all other tracks unchanged

## Cautions
- Rule table not provided; assumes consistent edit behavior for K1+direct relationship
- Does not account for potential toggle behavior (add/remove cycles)
- Specific target track (AE) inferred from examples, but not explicitly defined in rules

Current observations and environment feedback always override this skill.