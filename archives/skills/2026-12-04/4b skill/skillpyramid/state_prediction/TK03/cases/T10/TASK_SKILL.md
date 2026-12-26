# Predict Valve V3 Effect Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3, given the initial levels and comparison result.

## Possible Strategies
1. Identify V3's connected tanks (C and D)
2. Determine comparison result (LOW) between C and D
3. Apply V3's fixed effect pattern for LOW comparison
4. Calculate new levels with zero-clamping

## Retrieved Lessons
- V3's LOW comparison (C < D) triggers C increases by +1, D remains unchanged (state-prediction-tk03-h08)
- Zero-clamping is required for all tanks after adjustments (state-prediction-tk03-h11)
- Consistent application of valve rules for LOW comparisons (valve-comparison-level-prediction)

## Execution Checklist
1. **Compare Tanks**: Verify C (5) < D (8) → LOW comparison
2. **Apply V3 Rule**: 
   - C increases by +1 → 5 → 6
   - D remains unchanged → 8
3. **Update Levels**: 
   - A: 0 (unchanged)
   - B: 0 (unchanged)
   - C: 6 (new value)
   - D: 8 (unchanged)
4. **Validate**: All values ≥ 0, no clamping needed
5. **Output**: Final levels [0, 0, 6, 8]

## Cautions
- Ensure comparison is evaluated between C and D
- Verify valve-specific effect patterns (LOW case for V3)
- Apply zero-clamping after all changes
- Note unverified cases for V3 HIGH comparison (state-prediction-tk03-h08)
- Confirm consistency with observed trajectory patterns (state-prediction-tk03-h11)