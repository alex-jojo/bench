# Valve Comparison Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to four tanks based on comparison between assigned tanks of a specified valve. Each valve's effect depends on the relationship (HIGH, EQUAL, LOW) between its controlled tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the left tank to the right tank (HIGH if left > right, EQUAL if equal, LOW if left < right).
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp tank levels to zero if negative.

## Retrieved Lessons
- **V3 (C/D) LOW case**: Delta [0, 0, -1, +1] (from state-prediction-tk08-h13).
- **Delta application logic**: Apply all four updates simultaneously using next_state[i] = max(0, before[i] + delta[i]).

## Execution Checklist
1. **Identify valve**: Confirm the specified valve is V3.
2. **Determine comparison_case**: For V3, compare C (3) and D (7). Since C < D, comparison_case is LOW.
3. **Retrieve delta vector**: From rules, V3 LOW case delta is [0, 0, -1, +1].
4. **Apply delta**: 
   - A: 5 + 0 = 5
   - B: 3 + 0 = 3
   - C: 3 + (-1) = 2
   - D: 7 + 1 = 8
5. **Clamp values**: All results are non-negative, so no changes needed.

## Cautions
- Assumes rule table is accessible and matches the provided trajectory.
- Only applies to the specific valve and comparison case described in the rule table.
- Tank levels are clamped to zero if negative, as per the benchmark rules.