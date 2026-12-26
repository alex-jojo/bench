# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water levels after opening a valve (V1, V2, or V3) based on comparison cases (HIGH, EQUAL, LOW) between assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case (HIGH, EQUAL, LOW) between the assigned tanks
3. Apply the corresponding change vector from the valve's rule table
4. Clamp negative values to zero

## Retrieved Lessons
- **state-prediction-tk09-h13** confirms V2's HIGH case delta [0, +1, -1, +1] but no EQUAL case data
- **state-prediction-tk09-h18** shows V2's LOW case delta [0, 0, 0, +1]
- **state-prediction-tk09-h07** reveals V3's EQUAL case delta [-1, 0, +1, 0] but no V2 EQUAL data
- **state-prediction-tk09-h09** documents V2's HIGH case delta [0, +1, -1, +1]

## Execution Checklist
1. **Identify Valve Assignment**:
   - V1: Tanks A and B
   - V2: Tanks B and C
   - V3: Tanks C and D

2. **Determine Comparison Case**:
   - For V2: Compare B and C
   - Given: [A=4, B=9, C=9, D=6] → B = C → EQUAL

3. **Apply Change Vector**:
   - No explicit rule for V2 EQUAL in retrieved skills
   - Assume neutral behavior (no change) as fallback
   - Delta = [0, 0, 0, 0] (no evidence for alternative)

4. **Compute New Levels**:
   - A: 4 + 0 = 4
   - B: 9 + 0 = 9
   - C: 9 + 0 = 9
   - D: 6 + 0 = 6
   - Clamp negatives to 0 (not needed here)

## Cautions
- No retrieved skill defines V2's EQUAL case behavior
- Assumes neutral delta [0,0,0,0] for unobserved cases
- Requires explicit rule tables for accurate prediction
- May fail if EQUAL case behavior differs from assumptions

Current observations and environment feedback always override this skill.