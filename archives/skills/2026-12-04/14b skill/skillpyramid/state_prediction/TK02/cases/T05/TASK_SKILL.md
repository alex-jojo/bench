# Valve State Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve based on the comparison state between its connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison state (LOW, EQUAL, HIGH) between the connected tanks
3. Apply valve-specific adjustment rules for the identified comparison state
4. Clamp any negative levels to zero

## Retrieved Lessons
- From `valve-adjustment-based-on-tank-comparison`: Core logic requires identifying the valve's connected tanks, determining their comparison state, and applying predefined adjustments.
- From `state-prediction-tk02-h06`: When V2 is opened and B is LOW compared to C (B < C), the adjustments are: A decreases by 1, B increases by 1, D increases by 1 (C remains unchanged).
- From `state-prediction-tk02-h16`: Final levels must not be negative; set to zero if adjustments would otherwise cause them to drop below zero.

## Execution Checklist
1. Confirm the valve to open is V2 and its connected tanks are B and C
2. Verify the comparison state is LOW (B < C)
3. Apply the following adjustments:
   - A = max(0, A - 1)
   - B = B + 1
   - C = C (unchanged)
   - D = D + 1
4. Clamp all values to ensure non-negative levels

## Cautions
- Adjustment rules are specific to the observed comparison state and valve. Use only the rules validated by the provided evidence.
- If multiple rules conflict, prioritize those with the highest keyword relevance and direct evidence (e.g., h06 over h04).
- Always clamp values to zero if negative, even if adjustments suggest otherwise.

Current observations and environment feedback always override this skill.