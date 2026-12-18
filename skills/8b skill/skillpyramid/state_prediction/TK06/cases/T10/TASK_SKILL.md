# Valve State Prediction TK06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve (V1, V2, or V3) by determining the comparison case between connected tanks and applying standardized delta vectors via a shared operation.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare the two tanks connected to the valve to determine comparison_case (HIGH/EQUAL/LOW)
3. Retrieve the delta vector for the valve and comparison_case from predefined rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **Valve V1 (A ↔ B)**: 
  - **EQUAL**: Delta = `[0, 0, 0, 0]` (no change)
  - **HIGH**: Delta = `[+1, 0, -1, +1]`
  - **LOW**: Delta = `[-1, 0, 0, 0]`
- **Valve V2 (B ↔ C)**:
  - **EQUAL**: Delta = `[0, 0, 0, 0]`
  - **HIGH**: Delta = `[0, 0, 0, 0]`
  - **LOW**: Delta = `[0, 0, 0, 0]`
- **Valve V3 (C ↔ D)**:
  - **EQUAL**: Delta = `[0, 0, 0, 0]`
  - **HIGH**: Delta = `[0, +1, -1, +1]`
  - **LOW**: Delta = `[0, +1, 0, -1]`

## Execution Checklist
1. **Identify Valve**: Confirm action is V1
2. **Determine Comparison Case**: 
   - Compare A (9) and B (9) → EQUAL
3. **Retrieve Delta Vector**: 
   - V1 EQUAL → `[0, 0, 0, 0]`
4. **Apply Delta Vector**:
   - A: max(0, 9 + 0) = 9
   - B: max(0, 9 + 0) = 9
   - C: max(0, 5 + 0) = 5
   - D: max(0, 3 + 0) = 3
5. **Final Levels**: [9, 9, 5, 3]

## Cautions
- Ensure comparison uses original before state values
- Delta vectors are valve-specific and comparison-case-specific
- All four tanks require simultaneous updates
- Resulting levels must be clamped to minimum 0
- EQUAL cases for all valves default to no change if rules are missing

Current observations and environment feedback always override this skill.