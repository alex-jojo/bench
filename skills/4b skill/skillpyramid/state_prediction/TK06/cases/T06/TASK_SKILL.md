# Valve V1 High Comparison Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 with a HIGH comparison between tanks A and B.

## Possible Strategies
1. **Confirm Comparison**: Verify that the comparison between tanks A and B is HIGH (A > B).
2. **Apply V1 Effect**: Use the fixed rule for V1 when the comparison is HIGH: decrease tank A by 1, leave tank B unchanged.
3. **Update Tank Levels**: Apply the changes simultaneously, ensuring no tank level goes below zero.

## Retrieved Lessons
- **Valve-Driven Tank Level Adjustments**: V1 (A & B) decreases A by 1 when A > B (HIGH).
- **Valve Effects Based on Comparison**: V1 HIGH (A > B) results in A-1, B-0.
- **Valve-Driven Tank Level Prediction**: Consistent rule for V1 HIGH: A decreases by 1, B remains.

## Execution Checklist
- **Check Comparison**: Confirm A > B (HIGH) before applying V1.
- **Apply V1 Effect**: 
  - Tank A: Decrease by 1 (clamp to 0 if negative).
  - Tank B: No change.
  - Tanks C and D: No change (only V1 is active).
- **Validate Output**: Ensure all levels are nonnegative integers.

## Cautions
- Assumes the comparison is accurate and valve effects are fixed.
- If environment feedback contradicts expectations, re-evaluate the comparison or valve rules.
- Inconsistent rules in retrieved skills (e.g., conflicting V1 HIGH effects) may require further data validation.