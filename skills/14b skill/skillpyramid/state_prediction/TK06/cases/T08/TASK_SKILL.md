# Valve Action Prediction for TK06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for four-tank system after opening valve V2 based on comparison cases and predefined delta vectors

## Possible Strategies
1. Identify valve V2's assigned tanks (B and C)
2. Confirm LOW case (B < C) from initial observation [3,5,7,3]
3. Apply delta vector from rule table for V2-LOW case
4. Clamp values to non-negative if needed

## Retrieved Lessons
- From state-prediction-tk06-h08: V2-LOW case uses [+1, 0, -1, -1] delta vector
- From state-prediction-tk06-h05: Confirmed V2-LOW pattern matches across multiple trajectories
- From valve-action-rules-based-on-tank-comparison-cases: Delta application must be simultaneous and non-negative

## Execution Checklist
1. Confirm valve assignment: V2 → B and C
2. Validate comparison case: B=5 < C=7 → LOW
3. Apply delta vector: [A+1, B+0, C-1, D-1]
4. Calculate new levels: 
   - A: 3 + 1 = 4
   - B: 5 + 0 = 5
   - C: 7 - 1 = 6
   - D: 3 - 1 = 2
5. Clamp values (none needed here)
6. Return final state [4, 5, 6, 2]

## Cautions
- Requires access to rule table for delta vectors (assumed provided)
- Assumes simultaneous application of changes
- Must clamp values to ≥0 if negative results occur
- Conflicting rules in EQUAL cases require additional data

Current observations and environment feedback always override this skill.