# Valve V2 High Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V2 with a HIGH comparison case (B > C) using predefined delta vectors.

## Possible Strategies
1. Identify valve V2 (assigned to B and C)
2. Compare B and C: B (6) > C (5) → HIGH
3. Apply V2-HIGH delta vector [0, +1, 0, +1]
4. Update all tanks simultaneously: A=2+0=2, B=6+1=7, C=5+0=5, D=9+1=10
5. Clamp negative values (none needed)

## Retrieved Lessons
- V2-HIGH delta vector [0, +1, 0, +1] from trajectory H13
- Comparison case determination from tank values (B > C)
- Simultaneous updates to all tanks regardless of valve assignment

## Execution Checklist
- Confirm valve is V2
- Verify B (6) > C (5) → HIGH
- Apply delta vector [0, +1, 0, +1]
- Calculate new levels: [2, 7, 5, 10]
- Ensure all values are non-negative

## Cautions
- Assumes delta vector exists for V2-HIGH
- Clamping is required for negative values
- This prediction is based on observed patterns from trajectory H13
- Actual outcomes may vary if untested rules apply