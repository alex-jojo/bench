# Valve Effects Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specific valve based on a comparison between its assigned tanks. The valve's effect is determined by the comparison result (HIGH, EQUAL, LOW) and applied simultaneously to connected tanks.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its assigned tanks.
2. Compare the levels of the valve's assigned tanks to determine the comparison result.
3. Apply the pre-defined four-tank change pattern based on the comparison result.
4. Clamp all tank levels to zero if negative.

## Retrieved Lessons
- **V1 (A-B):** When comparison is **HIGH** (A > B), the four-tank change is **[+1, 0, -1, +1]**. This rule is supported by trajectory H13 but contradicted in step 6 of H13, suggesting potential data inconsistency.
- **V2 (B-C):** When comparison is **HIGH** (B > C), the four-tank change is **[+1, -1, 0, -1]**. This rule is supported by trajectory H12 but contradicted in step 2 of H12.
- **V3 (C-D):** When comparison is **LOW** (C < D), the four-tank change is **[0, 0, 0, -1]**. This rule is supported by trajectory H12.

## Execution Checklist
1. **Identify the valve** (V1, V2, or V3) and its assigned tanks (A-B, B-C, or C-D).
2. **Compare the assigned tanks' levels**:
   - If **HIGH** (left > right), apply the corresponding change pattern.
   - If **EQUAL** (left = right), apply the corresponding change pattern.
   - If **LOW** (left < right), apply the corresponding change pattern.
3. **Apply the valve's effect**:
   - For **V1 (A-B)** with HIGH: A increases by 1, B remains unchanged, C decreases by 1, D increases by 1.
   - For **V2 (B-C)** with HIGH: A increases by 1, B decreases by 1, C remains unchanged, D decreases by 1.
   - For **V3 (C-D)** with LOW: C remains unchanged, D decreases by 1.
4. **Clamp all tank levels to zero** if any result is negative.

## Cautions
- Assumes the valve's change rules are consistent across all comparison states. Does not handle dynamic rule changes or missing valve definitions.
- Trajectory H13 shows a conflict in V1's effect for HIGH comparisons, suggesting potential data inconsistencies. Use the provided rules as per the retrieved skills, but verify with environment feedback if discrepancies arise.
- Only the specified valve is active at any time; other valves are inactive and do not affect the tanks.