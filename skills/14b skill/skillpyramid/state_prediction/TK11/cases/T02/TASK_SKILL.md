# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a valve (V1, V2, or V3) based on comparison cases (HIGH/LOW/EQUAL) and predefined delta vectors.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the valve-case specific delta vector from predefined rules
4. Apply delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-comparison-delta-application**: Provides standardized delta vector application and clamping logic for nonnegative values.
- **state-prediction-tk11-h01**: Defines specific delta vectors for V1 (EQUAL/LOW/HIGH) and observed behavior patterns.
- **state-prediction-tk11-h14**: Emphasizes validation of delta vectors against observed trajectory cases.

## Execution Checklist
1. **Identify valve** (V1, V2, or V3) and its assigned tanks
   - V1: A-B
   - V2: B-C
   - V3: C-D
2. **Determine comparison case** (HIGH, LOW, EQUAL) between assigned tanks
   - Use current water levels from observation
3. **Retrieve delta vector** for the valve-case combination
   - Example: V1-LOW → [+1, -1, 0, +1]
4. **Apply delta vector** to all four tanks simultaneously
   - A = before[0] + delta[0]
   - B = before[1] + delta[1]
   - C = before[2] + delta[2]
   - D = before[3] + delta[3]
5. **Clamp negative values** to zero
   - next_state[i] = max(0, before[i] + delta[i])

## Cautions
- Requires access to predefined delta vectors for specific valve-case combinations
- Assumes comparison cases are already determined (not part of this skill)
- Does not handle unobserved or conflicting cases (e.g., V2-EQUAL)
- Delta vectors may have non-intuitive effects on non-connected tanks (e.g., V1 affecting D)

Current observations and environment feedback always override this skill.