# Track Map Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 button given initial track configuration and inspection pair AB relationship

## Possible Strategies
1. Classify AB relationship as direct (track exists)
2. Apply rule: When AB is direct, K1 removes a track connected to A or B
3. Select target track based on historical patterns (AD in previous examples)
4. Update track configuration by removing the identified track

## Retrieved Lessons
- From state-prediction-r03-h02: When AB is direct, K1 removes a track connected to A or B (e.g., AD)
- From state-prediction-r03-h12: K1 with direct AB relationship removes AD in observed examples
- From state-prediction-r03-h05: K1 removes BE when AB is indirect, but this doesn't apply to our case

## Execution Checklist
1. Verify initial tracks contain AB (direct relationship)
2. Identify tracks connected to A (AC, AD, AE, AB) or B (AB, BD, BE)
3. Apply rule: Remove one of these connected tracks (historically AD)
4. Update track list by removing the selected track

## Cautions
- Rule application depends on hidden rule table that may vary
- Track selection for removal might depend on additional factors not fully documented
- Assumes consistent button behavior across states as observed in training data

Current observations and environment feedback always override this skill.