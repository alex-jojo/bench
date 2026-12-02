# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison between its assigned tanks.

## Possible Strategies
1. Identify the valve's target tanks (A/B for V1, B/C for V2, C/D for V3).
2. Determine the comparison result (HIGH, EQUAL, or LOW) between the assigned tanks.
3. Apply the fixed four-tank changes based on the comparison result.
4. Clamp any resulting negative values to zero.

## Retrieved Lessons
- **Valve V1 (A & B):** When A > B (HIGH), B decreases by 1, and A increases by 1.
- **Clamping Rules:** If any tank's level becomes negative after changes, set it to zero.
- **Comparison Logic:** Use HIGH when left tank > right tank, EQUAL when they match, and LOW when left < right.

## Execution Checklist
1. **Identify Valve Targets:** V1 affects tanks A and B.
2. **Compare Assigned Tanks:** A (9) > B (7) → HIGH.
3. **Apply Valve Effects:** 
   - A increases by 1 → 9 → 10
   - B decreases by 1 → 7 → 6
   - C and D remain unchanged → 7, 8
4. **Clamp Negative Values:** All values are non-negative, so no changes needed.

## Cautions
- Assumes comparison logic is consistent across instances; may need adjustment if valve effects vary between benchmarks.
- If the comparison result is EQUAL or LOW, follow the corresponding rules from retrieved skills.
- Always verify that the valve's effect aligns with the problem's fixed four-tank changes for the given comparison.