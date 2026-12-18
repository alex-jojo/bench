# Valve Action Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve (V1, V2, or V3) by applying standardized delta vectors based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the valve (V1/V2/V3) and its connected tanks
2. Compare the connected tanks to determine comparison_case (HIGH/EQUAL/LOW)
3. Retrieve the delta vector for the valve and comparison_case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp values to zero if negative

## Retrieved Lessons
- **Valve V3 (C ↔ D) HIGH comparison**: Delta vector [0, +1, -1, +1] (from state-prediction-tk06-h15)
- **Comparison case determination**: Compare left tank > right tank for HIGH (state-prediction-tk06-h12)
- **Delta application**: Use apply-delta-vector-based-on-comparison for simultaneous updates (apply-delta-vector-based-on-comparison)

## Execution Checklist
1. **Validate Valve**: Confirm action is V3
2. **Determine Comparison Case**: 
   - Compare C (7) and D (5) → C > D → HIGH
3. **Retrieve Delta Vector**: 
   - V3 HIGH → [0, +1, -1, +1]
4. **Apply Delta Vector**:
   - A: 1 + 0 = 1
   - B: 5 + 1 = 6
   - C: 7 - 1 = 6
   - D: 5 + 1 = 6
5. **Clamp Values**: All values ≥ 0

## Cautions
- Assumes delta vector [0, +1, -1, +1] for V3 HIGH is correct
- No data for EQUAL cases with V3
- Verify delta vector matches expected rules for the valve and comparison case

Current observations and environment feedback always override this skill.