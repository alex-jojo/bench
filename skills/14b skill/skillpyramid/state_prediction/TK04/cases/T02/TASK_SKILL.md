# Valve Effect Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3), using tank comparison states (HIGH/LOW/EQUAL) and fixed change patterns.

## Possible Strategies
1. Use shared comparison logic to determine the state of connected tanks for the opened valve
2. Apply pre-defined four-tank changes based on valve type and comparison state
3. Clamp any negative levels to zero after applying changes

## Retrieved Lessons
- **tank-comparison-based-valve-effect**: Provides deterministic logic for comparing connected tanks (e.g., V1 compares A vs B)
- **state-prediction-tk04-h17**: Defines V1 EQUAL as "no change" and V2 EQUAL as "B+1, C+1"
- **state-prediction-tk04-h12**: Suggests V1 EQUAL changes as "A-1, C+1" but is limited to V1/V3 only
- **state-prediction-tk04-h01**: Shows V1 HIGH as "A-1, B+1" but lacks EQUAL rules for V1

## Execution Checklist
1. Identify the valve's connected tank pair:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Compare the levels of the connected tanks:
   - HIGH if left > right
   - LOW if left < right
   - EQUAL if left == right
3. Apply the following valve-specific rules:
   - **V1 (A-B)**:
     - HIGH: A-1, B+1, C-1, D+1
     - LOW: B+1, C-1, D+1, A unchanged
     - EQUAL: No change (per H17 verification)
   - **V2 (B-C)**:
     - HIGH: A+1, B-1, C+1, D unchanged
     - LOW: B+1, C-1, others unchanged
     - EQUAL: B+1, C+1, others unchanged
   - **V3 (C-D)**:
     - HIGH: C-1, D+1, B-1, A unchanged
     - LOW: C+1, D-1, others unchanged
     - EQUAL: D+1, others unchanged
4. Clamp any resulting negative levels to 0

## Cautions
- Only applies to V1/V2/V3 with documented patterns (unobserved states remain undefined)
- Prioritize trajectory-specific rules (e.g., H17's V1 EQUAL = no change) over partial patterns
- Negative levels must be clamped to 0 as per problem constraints
- Do not assume change patterns for unobserved comparison states (e.g., V1 LOW)

Current observations and environment feedback always override this skill.