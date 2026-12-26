# Valve Impact V1 Low Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 with a LOW comparison between tanks A and B.

## Possible Strategies
1. Analyze the comparison result (LOW) for V1's assigned tanks (A/B)
2. Apply the deterministic effect for V1 LOW: B increases by 1, C decreases by 1
3. Clamp all tank levels to ≥0 after applying changes

## Retrieved Lessons
- V1 LOW: B → +1, C → -1 (valve-impact-rules)
- Changes apply simultaneously to assigned tanks (valve-impact-rules-framework)
- Negative values must be clamped to 0 (valve-impact-rules-framework)

## Execution Checklist
1. Confirm comparison result is LOW for V1's tanks (A/B)
2. Apply B+1 and C-1 to the current levels
3. Clamp all tanks to nonnegative values
4. Output final [A, B, C, D] levels

## Cautions
- Only apply changes to tanks A/B/C as per V1's assignment
- Verify that C's value doesn't go below 0 after decrement
- This skill assumes the comparison result is accurate and complete

Current observations and environment feedback always override this skill.