# Valve-Driven Tank Level Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3, given the initial levels and comparison result.

## Possible Strategies
1. **Analyze Comparison**: Determine the relationship between tanks C and D (since V3 affects C and D).
2. **Apply V3 Effect**: Based on the comparison result (LOW, EQUAL, or HIGH), apply the fixed changes to C and D.
3. **Update Tank Levels**: Apply changes simultaneously to all tanks, clamping negative values to zero.

## Retrieved Lessons
- **Valve Effects**: V3's effect depends on the comparison between C and D. When C < D (LOW), C increases by 1 and D decreases by 1.
- **Clamping**: Negative tank levels are clamped to zero after applying changes.
- **Consistency**: Valve effects are strictly determined by the comparison of assigned tanks, not other tanks.

## Execution Checklist
1. **Check Comparison**: 
   - If C < D (LOW): C increases by 1, D decreases by 1.
   - If C = D (EQUAL): No change to C or D.
   - If C > D (HIGH): C decreases by 1, D increases by 1.
2. **Apply Changes**:
   - Update C and D based on the comparison result.
   - A and B remain unchanged.
3. **Clamp Values**:
   - Ensure all tank levels are nonnegative. If any level becomes negative, set it to zero.

## Cautions
- **Comparison Interpretation**: Ensure the comparison between C and D is correctly identified (LOW, EQUAL, or HIGH).
- **Valve Effects**: Follow the fixed rules for V3's effect based on the comparison, not conflicting inferred rules from other skills.
- **Clamping**: Always clamp negative values to zero after applying changes, even if the comparison suggests no change.

Current observations and environment feedback always override this skill.