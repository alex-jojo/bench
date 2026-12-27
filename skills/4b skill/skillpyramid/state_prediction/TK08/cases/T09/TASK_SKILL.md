# Valve Comparison Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to four tanks based on comparison between assigned tanks of a specified valve. Each valve's effect depends on the relationship (HIGH, EQUAL, LOW) between its controlled tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the left tank to the right tank (HIGH if left > right, EQUAL if equal, LOW if left < right).
3. Apply the fixed delta vector for the valve and comparison case to all four tanks.
4. Clamp tank levels to zero if negative.
5. Return updated levels [A, B, C, D].

## Retrieved Lessons
- **V1 (A/B) in EQUAL case**: Delta `[+1, -1, -1, 0]` (from state-prediction-tk08-h13).
- **Valve-specific delta lookup**: Use rules derived from trajectory steps (e.g., V1 EQUAL delta in h13).
- **Simultaneous updates**: All four tanks are updated with the same delta vector, even if the valve only connects to two tanks.

## Execution Checklist
1. **Identify valve**: Confirm action is "V1" (assigned to tanks A and B).
2. **Determine comparison_case**: Compare A (9) and B (9) → EQUAL.
3. **Retrieve delta vector**: From state-prediction-tk08-h13, V1 EQUAL → delta `[+1, -1, -1, 0]`.
4. **Apply delta to all tanks**:
   - A: 9 + 1 = 10
   - B: 9 + (-1) = 8
   - C: 7 + (-1) = 6
   - D: 9 + 0 = 9
5. **Clamp negative values**: All values are non-negative, so no changes needed.

## Cautions
- Delta vectors depend on the rule table, which is not provided here. Ensure comparison_case is correctly calculated from the before state.
- The trajectory confirms rules for V1 EQUAL, but other comparison cases (e.g., V2 EQUAL) remain untested.
- Always verify that the delta vector matches the valve and comparison case as defined in the rules.

Current observations and environment feedback always override this skill.