# Valve Effect Inference for V3 with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank levels after opening V3 when the comparison between C and D is EQUAL.

## Possible Strategies
1. **Identify Valve V3's Effect**: For EQUAL comparison (C = D), V3 does not alter tanks C or D.
2. **Apply Zero Changes**: Since V3's effect is inactive for EQUAL, tanks A, B, C, and D remain unchanged.
3. **Validate Non-Negativity**: Ensure all tank levels are non-negative (already satisfied in this case).

## Retrieved Lessons
- **state-prediction-tk08-h15**: For V3, EQUAL comparison results in no change to C or D.
- **state-prediction-tk08-h20**: V3's EQUAL case triggers no modifications to C or D.
- **valve-effect-inference-abstract**: EQUAL comparisons trigger fixed four-tank changes based on valve-specific rules, which for V3 are zero.

## Execution Checklist
- **Check Comparison**: C (8) equals D (8) → EQUAL.
- **Apply V3 Effect**: No changes to C or D.
- **Update All Tanks**: A (4), B (6), C (8), D (8) remain unchanged.

## Cautions
- Assumes valve effect rules are consistent across instances.
- Validates that tank levels remain non-negative (already satisfied here).
- If the comparison were HIGH or LOW, different rules would apply, but EQUAL triggers no changes.