# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on pre-opening comparisons between connected tanks.

## Possible Strategies
1. Confirm the comparison state (HIGH/EQUAL/LOW) between the tanks connected to the specified valve.
2. Apply the valve-specific adjustment rules for the comparison state.
3. Calculate new levels for all four tanks, ensuring simultaneous updates.
4. Clamp negative values to zero.

## Retrieved Lessons
- **Valve V2 (B-C) EQUAL Case:** When B equals C, B decreases by 1, C decreases by 1. This is derived from the `valve-comparison-adjustment` skill and validated in trajectory H10 where B and C both decreased by 1 during an EQUAL comparison.
- **Simultaneous Updates:** All four tanks are affected simultaneously, even if only two are directly connected to the valve. This is inferred from trajectory H10, where opening V2 with an EQUAL comparison also affected tank A.
- **Clamping Rule:** If a resulting level is below zero, set it to zero. This is explicitly stated in the problem description.

## Execution Checklist
1. **Confirm Comparison:** For valve V2, check if B equals C. In this case, B=6 and C=6, so the comparison is EQUAL.
2. **Apply V2 EQUAL Rule:** 
   - Tank B: 6 - 1 = 5
   - Tank C: 6 - 1 = 5
   - Tank A: 1 (unchanged, as per trajectory H10)
   - Tank D: 8 (unchanged, as per trajectory H10)
3. **Clamp Values:** All resulting values are non-negative, so no clamping is needed.
4. **Output Result:** Final levels [1, 5, 5, 8].

## Cautions
- **Unresolved Cases:** The skill assumes the EQUAL comparison for V2 is correctly applied. If other comparisons (HIGH/LOW) are encountered, additional rules may be required.
- **Simultaneous Updates:** Ensure all tank levels are updated at once, even if only two are directly connected to the valve.
- **Clamping:** Always check for negative values after applying adjustments.

Current observations and environment feedback always override this skill.