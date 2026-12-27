# Valve Comparison Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to four tanks based on valve type and comparison case between its assigned tanks. Each valve's effect depends on the relationship (HIGH, EQUAL, LOW) between its controlled tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the left tank to the right tank (HIGH if left > right, EQUAL if equal, LOW if left < right).
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp tank levels to zero if negative.

## Retrieved Lessons
- **Valve V2 (B/C) in EQUAL case**: Delta vector `[-1, -1, 0, 0]` (A and B decrease by 1, C and D remain unchanged). This is confirmed by trajectory steps H13 and H10.
- **Delta application**: All four tanks are updated simultaneously using `next_state[i] = max(0, before[i] + delta[i])`.
- **Clamping**: Negative values are set to zero, ensuring non-negative tank levels.

## Execution Checklist
1. **Identify valve**: Confirm the specified valve is V2 (assigned to B and C).
2. **Determine comparison case**: Compare B and C. Since before levels are [6, 4, 4, 6], B=4 and C=4 → EQUAL.
3. **Retrieve delta vector**: Use rules for V2 in EQUAL case → `[-1, -1, 0, 0]`.
4. **Apply delta**: 
   - A: 6 - 1 = 5
   - B: 4 - 1 = 3
   - C: 4 + 0 = 4
   - D: 6 + 0 = 6
5. **Clamp values**: All results are non-negative, so no clamping is needed.

## Cautions
- Delta vectors are fixed per valve and comparison case; ensure rule table is correctly referenced.
- Negative values must be clamped to zero.
- Rules are based on the provided trajectory (H13, H10) and may not generalize beyond tested cases.
- If the comparison case is not explicitly covered in the rules (e.g., HIGH or LOW for V2), the skill cannot infer behavior and requires further evidence.

Current observations and environment feedback always override this skill.