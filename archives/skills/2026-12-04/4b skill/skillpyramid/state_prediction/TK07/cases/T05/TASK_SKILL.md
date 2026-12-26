# Valve V2 High Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with a HIGH comparison between B and C.

## Possible Strategies
1. Identify V2's assigned tanks (B and C)
2. Evaluate the B-C comparison (HIGH)
3. Apply the valve effect for V2 HIGH: C decreases by 1
4. Clamp all tank levels to non-negative values

## Retrieved Lessons
- Valve-impact-rules-framework: Maps valve assignments to tank pairs (V2: B/C)
- Valve-impact-rules: Defines HIGH comparison effect for V2 (C → -1)
- State-prediction-tk07-h03: Confirms V2 HIGH behavior (C decreases by 1)

## Execution Checklist
1. **Verify valve assignment**: V2 affects tanks B and C
2. **Evaluate comparison**: B (8) > C (7) → HIGH
3. **Apply effect**: 
   - B remains unchanged (8)
   - C decreases by 1 (7 → 6)
4. **Clamp values**: All tanks remain ≥0 ([6, 8, 6, 2])

## Cautions
- Only the specified valve's assigned tanks (B/C) are modified
- Changes are applied simultaneously, not sequentially
- Negative values are clamped to zero
- This strategy assumes the HIGH comparison is valid for V2
- If comparison type is unknown, use valve-impact-rule-inference for derivation

Current observations and environment feedback always override this skill.