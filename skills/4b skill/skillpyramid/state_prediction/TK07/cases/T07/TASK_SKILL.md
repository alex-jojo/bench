# Valve Impact Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening V3 based on pre-opening comparisons and fixed valve impact rules.

## Possible Strategies
1. Identify the comparison result (EQUAL) for tanks C/D.
2. Apply V3's fixed four-tank change pattern for EQUAL comparisons: B → +1, C → +1, D → +1.
3. Clamp all tank levels to non-negative values after applying changes.

## Retrieved Lessons
- **valve-impact-rules**: Defines deterministic changes for V3's EQUAL comparison (B+1, C+1, D+1).
- **state-prediction-tk07-h03**: Confirms EQUAL comparisons for V3 result in B, C, D increases.
- **valve-impact-rules-framework**: Ensures changes are applied simultaneously and clamped to zero if negative.

## Execution Checklist
- **Check comparison**: Verify tanks C and D are equal (CURRENT: 8 == 8).
- **Apply V3 effect**: 
  - B: 7 → 8 (+1)
  - C: 8 → 9 (+1)
  - D: 8 → 9 (+1)
- **Clamp values**: All tanks remain non-negative (no changes needed).
- **Output result**: [A, B, C, D] = [8, 8, 9, 9].

## Cautions
- Only apply changes for V3's assigned tanks (C/D) and any additional tanks specified by the comparison rule (B in this case).
- Ensure all tank levels are non-negative after changes; clamp to zero if negative.
- Verify that the comparison is between tanks C/D, not other pairs.