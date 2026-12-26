# Valve Effect Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, based on initial levels and comparison state (HIGH/LOW/EQUAL)

## Possible Strategies
1. Identify valve-connected tank pairs (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison state (HIGH/LOW/EQUAL) based on initial levels
3. Apply valve-specific change patterns based on comparison state
4. Clamp negative levels to 0

## Retrieved Lessons
- Tank comparison logic from "tank-comparison-based-valve-effect" determines the comparison state
- For V2 (B-C) with LOW comparison (B < C), "state-prediction-tk04-h01" indicates: B+1, C-1
- "state-prediction-tk04-h18" confirms V2 LOW is untested but follows consistent pattern
- "state-prediction-tk04-h07" shows V2 HIGH and EQUAL patterns but not LOW

## Execution Checklist
1. Confirm valve action is V2 (connects B and C)
2. Verify initial levels [A=9, B=5, C=8, D=1]
3. Determine comparison state: B (5) < C (8) → LOW
4. Apply V2 LOW pattern: B+1, C-1
5. Calculate new levels:
   - A remains 9
   - B becomes 5+1 = 6
   - C becomes 8-1 = 7
   - D remains 1
6. Clamp any negative values to 0 (none needed here)

## Cautions
- Valve change patterns are fixed but must be inferred from comparison context
- Only V2 LOW pattern is explicitly tested in retrieved skills
- Unverified patterns (e.g., V2 LOW in other trajectories) require validation
- Always clamp negative levels to 0 after applying changes

Current observations and environment feedback always override this skill.