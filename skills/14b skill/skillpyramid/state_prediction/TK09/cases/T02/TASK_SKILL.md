# Valve Action Prediction for Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, considering the comparison case (HIGH, EQUAL, LOW) between connected tanks.

## Possible Strategies
1. Identify the valve (V1, V2, V3) and its connected tanks.
2. Determine the comparison case (HIGH, EQUAL, LOW) between the connected tanks using the "before" state.
3. Retrieve the predefined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **state-prediction-tk09-h07** confirms that when V3 is opened and C=D (EQUAL), the delta vector is `[-1, -1, +1, 0]` (A-1, B-1, C+1, D-0).
- **state-prediction-tk09-h18** provides rules for V3 in HIGH (C > D) but not EQUAL.
- **state-prediction-tk09-h09** validates simultaneous state updates without cross-valve interactions.

## Execution Checklist
1. **Identify Valve**: Confirm the action is V3 (connected to C and D).
2. **Determine Comparison Case**: Check if C and D are EQUAL (given in the task).
3. **Apply Delta Vector**: Use `[-1, -1, +1, 0]` for V3 in EQUAL case.
4. **Update All Tanks**: 
   - A: 5 - 1 = 4
   - B: 2 - 1 = 1
   - C: 1 + 1 = 2
   - D: 1 + 0 = 1
5. **Clamp Negatives**: All values are non-negative, so no adjustment needed.

## Cautions
- Assumes the rule for V3 in EQUAL case is `[-1, -1, +1, 0]` (from H07). Unconfirmed cases require further data.
- Does not account for cross-valve interactions or rule conflicts.
- Clamping to zero may mask underlying dynamics if negative values are physically impossible.

Current observations and environment feedback always override this skill.