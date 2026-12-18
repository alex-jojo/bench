# Valve V3 HIGH Comparison Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with a HIGH comparison case.

## Possible Strategies
1. Identify valve V3 and its connected tanks (C and D)
2. Determine comparison case between C and D (HIGH, EQUAL, LOW)
3. Apply the predefined delta vector for V3 HIGH case
4. Update all four tanks simultaneously with zero clamping

## Retrieved Lessons
- Valve V3's HIGH comparison case uses delta vector [0, 0, -1, 0] based on observed patterns
- All tanks are updated simultaneously with delta values applied
- Tank levels are clamped to zero if negative

## Execution Checklist
1. Confirm valve identity: V3 (connected to C and D)
2. Compare C (7) and D (3): 7 > 3 → HIGH
3. Apply delta vector [0, 0, -1, 0] for V3 HIGH case
4. Calculate new levels:
   - A: max(0, 8 + 0) = 8
   - B: max(0, 7 + 0) = 7
   - C: max(0, 7 + (-1)) = 6
   - D: max(0, 3 + 0) = 3

## Cautions
- Ensure delta vector matches V3 HIGH case
- Verify simultaneous application across all tanks
- Clamp negative values to zero
- This solution assumes the delta vector [0, 0, -1, 0] for V3 HIGH based on retrieved patterns