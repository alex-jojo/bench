# Valve Impact Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3, applying deterministic changes based on the comparison of tanks C and D.

## Possible Strategies
1. Evaluate the comparison between tanks C and D (EQUAL in this case).
2. Apply the fixed four-tank changes for V3's EQUAL comparison.
3. Clamp all tank levels to nonnegative values if necessary.

## Retrieved Lessons
- **valve-impact-rules**: Specifies that for V3 EQUAL, B, C, and D increase by 1.
- **valve-impact-rules-framework**: Ensures only assigned tanks (C and D) are modified, but the specific rule for V3 EQUAL includes B.
- **state-prediction-tk07-h03**: Confirms that V3 EQUAL increases C by 1, but this may conflict with broader rules.

## Execution Checklist
- **Evaluate comparison**: Tanks C and D are equal (7 = 7).
- **Apply V3 EQUAL rule**: 
  - B increases by 1 (5 → 6)
  - C increases by 1 (7 → 8)
  - D increases by 1 (7 → 8)
- **Clamp values**: All tanks remain nonnegative, so no clamping is needed.

## Cautions
- Ensure the comparison is evaluated before applying valve effects.
- Verify that all changes are applied simultaneously.
- Follow the specific rules from valve-impact-rules even if they seem to affect non-assigned tanks.
- Current observations and environment feedback always override this skill.