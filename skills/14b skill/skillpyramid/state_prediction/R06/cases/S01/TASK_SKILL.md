# Track Modification Prediction for K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (inspection pair CD) based on pre-press relationship classification and rule-based edits

## Possible Strategies
1. Identify inspection pair CD and classify their relationship (direct/indirect/disconnected)
2. Apply rule-based edit based on relationship classification
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r06-h16: When K2 is pressed and CD is direct, add BC track
- From state-prediction-r06-h13: Direct relationship means a track exists between inspection pair stations
- From state-prediction-r06-h03: Relationship classification requires checking connectivity state

## Execution Checklist
1. Confirm inspection pair for K2 is CD
2. Check current tracks for CD presence (direct connection)
3. Apply rule: If CD is direct, add BC track
4. Maintain all other tracks (AB, AC, AD, AE, BD, CE, CD)

## Cautions
- Requires explicit rule table for precise edit determination
- Relationship classification depends on full connectivity state
- Rule for K2 when CD is direct is derived from state-prediction-r06-h16 and may not be explicitly documented in all retrieved skills

Current observations and environment feedback always override this skill.