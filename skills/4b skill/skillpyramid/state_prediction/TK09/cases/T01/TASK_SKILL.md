# Predict Valve Effect for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve based on comparison logic and fixed delta rules.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) from the action parameter.
2. Compare the assigned tanks for the valve:
   - V1: Compare A and B
   - V2: Compare B and C
   - V3: Compare C and D
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp all tank levels to zero or higher if negative.

## Retrieved Lessons
- **V1 (A & B) HIGH (A > B):** Delta `[0, -1, 0, 0]` (B decreases by 1)
- **V2 (B & C) LOW (B < C):** Delta `[0, 0, 0, +1]` (D increases by 1)
- **V3 (C & D) EQUAL (C = D):** Delta `[-1, -1, +1, 0]` (A and B decrease by 1, C increases by 1)
- **V3 (C & D) HIGH (C > D):** Delta `[0, 0, +1, 0]` (C increases by 1)

## Execution Checklist
1. **Identify Valve:** Confirm the action parameter is "V1".
2. **Compare Tanks:** For V1, compare A (9) and B (7). Since 9 > 7, the comparison is HIGH.
3. **Retrieve Delta:** Use the rule for V1 HIGH: `[0, -1, 0, 0]`.
4. **Apply Delta:** 
   - A: 9 + 0 = 9
   - B: 7 + (-1) = 6
   - C: 7 + 0 = 7
   - D: 8 + 0 = 8
5. **Clamp Values:** All values are non-negative, so no changes needed.

## Cautions
- Ensure the comparison is between the correct tank pairs (V1:A/B, V2:B/C, V3:C/D).
- Verify the delta rules match the valve and comparison case.
- Clamp values to zero if negative after all updates.
- Ambiguities in delta rules (e.g., V3 HIGH cases) require further evidence to resolve.