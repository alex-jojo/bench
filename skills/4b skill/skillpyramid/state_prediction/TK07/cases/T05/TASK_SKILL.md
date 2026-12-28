# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve, based on comparison-based delta rules.

## Possible Strategies
1. Identify the valve to open (e.g., V2).
2. Compare the assigned tanks before opening to determine the comparison case (HIGH, EQUAL, LOW).
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- Delta vectors for valves are determined by the comparison of their assigned tanks (e.g., V2 compares B and C).
- The rule table maps valves, comparison cases, and delta vectors (e.g., V2-HIGH may have a specific delta).
- All changes occur simultaneously, and tank levels are clamped to zero if negative.

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve (e.g., V2).
2. **Determine Comparison Case**: 
   - For V2, compare tanks B and C. 
   - If B > C: HIGH; if B = C: EQUAL; if B < C: LOW.
3. **Retrieve Delta Vector**: 
   - Use the rule table to find the delta for the valve and comparison case (e.g., V2-HIGH).
4. **Apply Delta**: 
   - Update all tanks: next_state[i] = max(0, before[i] + delta[i]).
   - Clamp negative values to zero.

## Cautions
- Ensure the comparison case is correctly determined based on the before state.
- Verify the delta vector matches the valve and comparison case from the rule table.
- Do not assume delta values; rely on the rule table provided by the environment.
- If the rule table is missing, the skill cannot proceed without additional data.

## Delta Vector Application
For the given task:
- Valve: V2 (controls B and C)
- Comparison: HIGH (B=8 > C=7)
- Delta vector (from rule table): [0, 0, -1, 0]
- Initial levels: [6, 8, 7, 2]
- Updated levels: 
  - A: max(0, 6 + 0) = 6
  - B: max(0, 8 + 0) = 8
  - C: max(0, 7 + (-1)) = 6
  - D: max(0, 2 + 0) = 2
- Final result: [6, 8, 6, 2]