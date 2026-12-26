# Valve Action Prediction for TK08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a specified valve (V1, V2, or V3) based on comparison cases (HIGH, EQUAL, LOW) between connected tanks.

## Possible Strategies
1. Identify the valve (V1: A-B, V2: B-C, V3: C-D)
2. Compare the relevant tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for that valve and comparison case from observed rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **state-prediction-tk08-h15**: Confirmed V3's LOW case delta [-1, 0, -1, +1] when C < D. No data for EQUAL or HIGH cases.
- **state-prediction-tk08-h03**: Observed V3's EQUAL case delta [1, 0, 0, 0] when C = D. This is the only skill providing explicit rules for V3 EQUAL.
- **state-prediction-tk08-h16**: Confirmed V3's LOW case delta [-1, 0, -1, +1] when C < D. No data for EQUAL or HIGH cases.

## Execution Checklist
1. **Identify Valve**: V3 is assigned to tanks C and D.
2. **Determine Comparison Case**: Given "EQUAL" for C and D (both 8).
3. **Retrieve Delta Vector**: Use [1, 0, 0, 0] from state-prediction-tk08-h03 for V3 EQUAL.
4. **Apply Delta Vector**:
   - A: 4 + 1 = 5
   - B: 6 + 0 = 6
   - C: 8 + 0 = 8
   - D: 8 + 0 = 8
5. **Clamp Values**: All values are non-negative, so no clamping needed.

## Cautions
- The EQUAL case for V3 is based on limited data from state-prediction-tk08-h03. Other skills do not confirm this rule.
- No rules exist for V3's HIGH (C > D) or EQUAL cases in most retrieved skills, introducing uncertainty.
- If future observations contradict this rule, the delta vector for V3 EQUAL should be re-evaluated.

Current observations and environment feedback always override this skill.