# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve, considering the comparison of assigned tanks before activation.

## Possible Strategies
1. **Identify the valve** specified in the action.
2. **Determine the comparison case** by comparing the relevant tanks of the valve.
3. **Retrieve the delta vector** for the valve and comparison case from predefined rules.
4. **Apply the delta vector** to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Delta Rules**: Delta vectors are determined by the comparison of assigned tanks (e.g., V2 compares B and C).
- **Comparison Cases**: Use HIGH, EQUAL, or LOW based on pre-activation tank levels.
- **Delta Application**: Changes are applied simultaneously to all tanks, with post-processing to ensure non-negative values.

## Execution Checklist
1. **Validate Input**: Confirm the valve (e.g., V2) and comparison case (e.g., EQUAL) from the action and before state.
2. **Determine Comparison Case**: 
   - For V2, compare tanks B and C. 
   - If equal (4 == 4), the comparison case is EQUAL.
3. **Apply Delta Vector**: 
   - Retrieve delta for V2 and EQUAL (e.g., [0, -1, 0, 0] as per state-prediction-tk07-h15).
   - Compute new levels: 
     - A: max(0, 2 + 0) = 2
     - B: max(0, 4 + (-1)) = 3
     - C: max(0, 4 + 0) = 4
     - D: max(0, 4 + 0) = 4
4. **Output Result**: Return the updated tank levels [2, 3, 4, 4].

## Cautions
- Ensure the delta vector matches the valve and comparison case exactly.
- Clamp all tank levels to zero if negative after applying deltas.
- Use the provided before state and action to avoid assumptions about missing rule tables.
Current observations and environment feedback always override this skill.