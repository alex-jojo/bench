# Valve V3 Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting levels of all four tanks after opening valve V3 based on the comparison of tanks C and D.

## Possible Strategies
1. **Evaluate the comparison** between tanks C and D to determine the relationship (HIGH, EQUAL, or LOW).
2. **Apply the predefined delta changes** for V3 based on the comparison result.
3. **Clamp all tank levels** to zero if they become negative after applying the changes.

## Retrieved Lessons
- **Valve Effects Based on Tank Comparisons**: Valve V3's effect is determined by the comparison between tanks C and D.
- **State Prediction TK12-H02**: For V3, when the comparison is HIGH (C > D), the delta is [0, 0, -1, 0].

## Execution Checklist
1. **Compare tanks C and D**: 
   - Current levels: C = 7, D = 3 → C > D → COMPARISON RESULT: HIGH.
2. **Apply V3's effect**:
   - For HIGH (C > D): 
     - A: 2 + 0 = 2
     - B: 4 + 0 = 4
     - C: 7 - 1 = 6
     - D: 3 + 0 = 3
3. **Clamp values**:
   - All levels are non-negative, so no clamping is needed.

## Cautions
- Ensure the comparison is based on pre-opening values.
- Verify that the effect application follows the specific rules for V3.
- Clamp values to zero if negative, even if not explicitly required by the comparison.
- Unresolved cases (e.g., EQUAL comparisons) require further evidence or refinement.

Current observations and environment feedback always override this skill.