# Predict Track Edit for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after pressing K1 button, modifying the track map based on the pre-press relationship between stations A and B.

## Possible Strategies
1. Classify the relationship between A and B as direct/indirect/disconnected
2. Apply K1's rule: remove AB track if direct, add AB if indirect/disconnected
3. Update the track map with the edit while preserving all other tracks

## Retrieved Lessons
- From state-prediction-r12-h12: K1 removes AB when direct (observed in steps 4-6), adds AB when indirect (step 5)
- From state-prediction-r12-h02: K1 removes BE when AB is direct (step 3), but this appears to be an exception
- From state-prediction-r12-h11: K1 removes AB when direct (steps 5-6), adds AB when disconnected

## Execution Checklist
1. Confirm AB is present in current tracks: [AB, AC, AD, AE, BC, BD, BE, CE, DE]
2. Classify relationship: direct (AB exists)
3. Apply K1 rule: remove AB track
4. Generate new track map: [AC, AD, AE, BC, BD, BE, CE, DE]

## Cautions
- Same action may have different effects in different states (e.g., H02 shows K1 removing BE when AB is direct)
- Always verify initial relationship before applying rule
- Rule appears inconsistent across some trajectories (e.g., H08 shows K1 removing CE when AB is direct)

Current observations and environment feedback always override this skill.