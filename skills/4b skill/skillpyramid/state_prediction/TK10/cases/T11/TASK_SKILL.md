# Valve Delta Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on a comparison case, applying fixed delta vectors derived from observed patterns.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Determine the active valve (V3) and its assigned tanks (C, D). Evaluate the comparison case (EQUAL) based on the before-state values of C and D.
2. **Retrieve Delta Vector**: Use the delta vector for V3 in the EQUAL case, derived from consistent trajectory examples (e.g., [1, 1, 0, -1] from state-prediction-tk10-h04).
3. **Apply Delta Vector**: Update all four tanks simultaneously using the retrieved delta vector, clamping values to zero if negative.

## Retrieved Lessons
- **Valve-Delta-Rule-Inference-Framework**: Abstract process for applying delta vectors based on valve comparisons.
- **State-Prediction-Tk10-H04**: Confirms V3's EQUAL case delta as [1, 1, 0, -1] for consistent trajectory examples.
- **Valve-Delta-Rule-Inference**: Ensures delta vectors are applied to all tanks regardless of valve assignment.

## Execution Checklist
- **Confirm Valve Identity**: Active valve is V3 (assigned to tanks C and D).
- **Determine Comparison Case**: C and D are equal (4 = 4), so comparison case is EQUAL.
- **Fetch Delta Vector**: Use [1, 1, 0, -1] for V3 in EQUAL case.
- **Apply Delta Vector**: 
  - A: 5 + 1 = 6
  - B: 8 + 1 = 9
  - C: 4 + 0 = 4
  - D: 4 - 1 = 3
- **Clamp Negative Values**: All values are non-negative, so no changes needed.

## Cautions
- **Rule Inconsistencies**: Conflicting data in some trajectory steps (e.g., state-prediction-tk10-h02) may require manual verification.
- **Ambiguity in Delta Vectors**: If multiple delta vectors exist for the same valve-comparison case, prioritize the one with the most consistent trajectory evidence.
- **Environment Feedback**: Always override this skill with current observations if discrepancies are detected.

Current observations and environment feedback always override this skill.