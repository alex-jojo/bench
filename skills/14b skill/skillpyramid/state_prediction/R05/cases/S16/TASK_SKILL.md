# Track Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1, considering the pre-press relationship of its inspection pair (AB).

## Possible Strategies
1. Classify AB's relationship (direct/indirect/disconnected) using existing tracks
2. Apply rule-based edit based on relationship classification
3. Update track map with the identified change

## Retrieved Lessons
- Button press effects depend on inspection pair relationship (state-prediction-r05-h05)
- K1 removes AB when AB is direct (state-prediction-r05-h20)
- Track modifications follow consistent rules for disconnected/direct states (state-prediction-r05-h08)

## Execution Checklist
1. Verify AB is present in initial tracks (direct connection)
2. Apply rule: When AB is direct, K1 removes AB
3. Remove AB from track list
4. Keep all other tracks unchanged

## Cautions
- Inconsistent behavior observed in some trajectories for K1 when AB is direct (e.g., adding DE instead of removing AB)
- Requires explicit rule table for precise edit determination
- Assumes consistent button behavior across states as per most supported rules

Current observations and environment feedback always override this skill.