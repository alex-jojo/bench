# Valve Level Prediction for Tank Configuration TK07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1/V2/V3) based on a comparison case (HIGH/EQUAL/LOW) between its connected tanks.

## Possible Strategies
1. **Identify Valve and Comparison**: Confirm the specified valve (V1) and compare its connected tanks (A-B). 
2. **Apply Delta Vector**: Use the predefined delta vector for V1-HIGH case: [0, -1, +1, 0].
3. **Simultaneous Update**: Adjust all four tanks using the delta vector.
4. **Clamp Values**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V1 (A-B) HIGH Case**: Δ = [0, -1, +1, 0] (from state-prediction-tk07-h11 and state-prediction-tk07-h06)
- **Comparison Logic**: HIGH means left tank (A) > right tank (B) - confirmed by initial levels [7, 5, 10, 3] (A=7 > B=5)
- **Delta Application**: All four tanks are updated simultaneously with the vector, even if the valve connects only two tanks.

## Execution Checklist
- **Valve Action**: V1 (confirmed in initial observation)
- **Comparison Case**: HIGH (A=7 > B=5)
- **Delta Vector**: [0, -1, +1, 0] (from resolved rules)
- **Tank Updates**:
  - A: 7 + 0 = 7
  - B: 5 + (-1) = 4
  - C: 10 + 1 = 11
  - D: 3 + 0 = 3
- **Clamping**: All values ≥ 0 (no adjustment needed)

## Cautions
- Assumes delta vector [0, -1, +1, 0] is valid for V1-HIGH (no conflicting rules found in retrieved skills)
- No evidence for EQUAL/LOW cases for V1, but task specifies HIGH
- No need for additional skills since delta vector is fully defined

Current observations and environment feedback always override this skill.