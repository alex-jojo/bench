# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1, V2, or V3) based on the comparison between the valve's associated tanks and apply fixed delta vectors.

## Possible Strategies
1. **Identify the valve**: Determine which valve (V1, V2, or V3) is specified in the action.
2. **Determine comparison_case**: Compare the levels of the valve's associated tanks (e.g., V2 compares B and C).
3. **Retrieve delta vector**: Use the delta vector specific to the valve and comparison_case (e.g., V2 with LOW comparison_case has delta [0, 0, +1, 0]).
4. **Apply delta vector**: Update all four tanks using the delta vector, ensuring no tank level drops below zero.
5. **Output results**: Provide the final tank levels after applying the delta.

## Retrieved Lessons
- **Valve V2 (B/C) with LOW comparison_case**: Delta vector is [0, 0, +1, 0] (e.g., step 4 in trajectory H02 and H06).
- **General process**: Follow the five-step framework to ensure correct delta application and non-negative tank levels.

## Execution Checklist
- **Identify valve**: Confirm the specified valve is V2.
- **Determine comparison_case**: Compare B (7) and C (10) → B < C → comparison_case is LOW.
- **Retrieve delta vector**: For V2 with LOW, delta is [0, 0, +1, 0].
- **Apply delta**: 
  - A: 3 + 0 = 3
  - B: 7 + 0 = 7
  - C: 10 + 1 = 11
  - D: 2 + 0 = 2
- **Clamp values**: All values are non-negative, so no adjustments needed.

## Cautions
- **Delta vector consistency**: Ensure the delta vector aligns with the specified valve and comparison_case as defined in the retrieved skills.
- **Tank level constraints**: Always clamp results to zero if negative, though this case does not require it.
- **Unresolved cases**: If the delta vector is not defined for the specified valve and comparison_case, further data or clarification is needed.