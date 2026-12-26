# Valve Effects Based on Equal Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 when the comparison between tanks C and D is EQUAL.

## Possible Strategies
1. Identify the comparison result (EQUAL) between tanks C and D.
2. Apply the fixed four-tank change for valve V3 when the comparison is EQUAL.
3. Clamp all tank levels to zero if negative.

## Retrieved Lessons
- **Valve V3** (C-D) has a fixed effect when the comparison is EQUAL: D decreases by 1, and C remains unchanged (as per state-prediction-tk10-h13 and valve-effects-based-on-tank-comparisons).
- **Tank levels** are updated simultaneously, and negative values are clamped to zero.

## Execution Checklist
- **Check comparison**: Confirm that tanks C and D are equal (4 and 4 in this case).
- **Apply V3 effect**: Decrease tank D by 1 (4 → 3), keep tank C unchanged (4 → 4).
- **Update all tanks**: No changes to tanks A and B (5 and 8 remain the same).
- **Clamp values**: Ensure all levels are non-negative (no clamping needed here).

## Cautions
- Assumes fixed valve effects per comparison type as defined in retrieved skills.
- Validates that all tank levels remain non-negative after adjustments.
- If the comparison is not EQUAL, this skill does not apply; use other valve-specific rules.