# Predict Tank Levels After Opening V3 with HIGH Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with a HIGH comparison case, applying fixed delta vectors for the specified valve and comparison.

## Possible Strategies
1. Confirm valve V3 activation and HIGH comparison case (C > D).
2. Apply the standardized delta vector for V3-HIGH comparison.
3. Clamp all values to ≥0 after applying deltas.

## Retrieved Lessons
- **Valve V3 HIGH (C > D)**: Delta vector is `[-1, -1, 0, +1]` (from state-prediction-tk02-h04).
- All four tanks receive the full delta vector simultaneously, even if non-connected tanks are not logically affected.
- Clamp negative values to zero after applying deltas.

## Execution Checklist
1. **Confirm Valve and Comparison**: 
   - Valve: V3
   - Comparison: HIGH (C=10 > D=2)
2. **Apply Delta Vector**:
   - Delta: `[-1, -1, 0, +1]`
3. **Update Tank Levels**:
   - A: max(0, 1 + (-1)) = 0
   - B: max(0, 9 + (-1)) = 8
   - C: max(0, 10 + 0) = 10
   - D: max(0, 2 + 1) = 3
4. **Final State**: [0, 8, 10, 3]

## Cautions
- Assumes delta vector `[-1, -1, 0, +1]` for V3-HIGH based on retrieved skill state-prediction-tk02-h04.
- Clamps negative values to zero as per problem constraints.
- No evidence for alternative delta vectors for V3-HIGH in provided skills.