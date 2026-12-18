# Valve Delta Vector Application for V1 EQUAL

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply predefined delta vectors to tank levels after opening valve V1 with an EQUAL comparison case.

## Possible Strategies
1. Identify valve V1 and confirm EQUAL comparison between tanks A and B.
2. Retrieve the delta vector for V1-EQUAL case from the rule table.
3. Apply the delta vector to all four tanks simultaneously with zero-clamping.

## Retrieved Lessons
- **Valve Delta Vector Application**: For V1-EQUAL, the delta vector is [0, 0, 0, 0] (no change).
- **Comparison Case Handling**: EQUAL means A and B levels are the same, so no adjustment is needed.
- **Tank Level Adjustment Rules**: All tanks use the same delta vector, even if not directly connected.

## Execution Checklist
1. **Identify Valve**: Confirm action is V1.
2. **Determine Comparison Case**: 
   - Compare A (9) and B (9). Since they are equal, comparison_case = EQUAL.
3. **Retrieve Delta Vector**: 
   - For V1-EQUAL, delta = [0, 0, 0, 0].
4. **Apply Delta Vector**: 
   - A: max(0, 9 + 0) = 9
   - B: max(0, 9 + 0) = 9
   - C: max(0, 9 + 0) = 9
   - D: max(0, 6 + 0) = 6

## Cautions
- Ensure delta vector [0, 0, 0, 0] is applied to all tanks.
- Verify zero-clamping is applied after all updates.
- This skill assumes no additional rules for V1-EQUAL beyond the provided delta vector.

Current observations and environment feedback always override this skill.