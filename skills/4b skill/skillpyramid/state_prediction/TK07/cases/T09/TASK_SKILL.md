# Valve Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve based on pre-opening tank comparisons and fixed valve effects.

## Possible Strategies
1. Evaluate the comparison between the tanks assigned to the valve (V1: A/B, V2: B/C, V3: C/D)
2. Apply the corresponding valve effect based on the comparison result (HIGH, EQUAL, LOW)
3. Clamp all tank levels to ≥0 after applying changes

## Retrieved Lessons
- **valve-impact-rules**: Defines deterministic effects for each valve based on tank comparisons
- **valve-impact-rules-framework**: Provides structure for mapping comparisons to valve effects
- **valve-impact-rule-inference**: Translates comparison results to specific tank level changes

## Execution Checklist
1. **Verify valve assignment**: V1 affects tanks A and B
2. **Evaluate comparison**: A (3) equals B (3) → EQUAL
3. **Apply V1 EQUAL effect**:
   - A → 3 + 1 = 4
   - B → 3 + 1 = 4
   - D → 9 - 1 = 8
   - C remains 4 (not affected by V1)
4. **Clamp values**: All levels are ≥0, no changes needed

## Cautions
- Ensure comparison is evaluated between correct tank pairs (V1: A/B)
- Verify valve-specific rules for the given comparison
- Apply changes simultaneously to all affected tanks
- When clamping, always set negative values to 0
- This skill assumes the valve-impact-rules framework is correctly implemented