# Predict Tank Levels After Opening Valve V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1, given the current levels and comparison result.

## Possible Strategies
1. **Analyze Comparison Result**: Determine the relationship between tanks A and B (V1's assigned tanks) before opening.
2. **Apply Valve Effect**: Based on the comparison (LOW, EQUAL, or HIGH), apply the fixed four-tank changes for V1.
3. **Update Tank Levels**: Apply changes simultaneously to all affected tanks, clamping negative values to zero.

## Retrieved Lessons
- **Valve-Driven Tank Level Prediction**: V1 affects tanks A and B. For a LOW comparison (A < B), A increases by 1, B remains unchanged.
- **State Prediction H19**: Confirms that for V1 LOW (A < B), A increases by 1, aligning with the core rule.
- **State Prediction H14**: Inferred rules for V1 LOW (A < B) support A increasing by 1, despite some trajectory inconsistencies.

## Execution Checklist
- **Check Comparison**: Verify the comparison between A and B (LOW in this case).
- **Apply V1 Effect**: 
  - If A < B (LOW): A increases by 1, B remains unchanged.
  - If A = B (EQUAL): No change.
  - If A > B (HIGH): A decreases by 1, B remains unchanged.
- **Update Levels**: 
  - Apply changes to A and B as per the comparison.
  - C and D remain unchanged.
  - Clamp all tank levels to zero if negative.

## Cautions
- **Comparison Accuracy**: Ensure the comparison is between the correct tanks (A and B for V1).
- **Environment-Specific Effects**: Fixed effects are tied to the benchmark's specific rules and may not generalize.
- **Clamping**: Always clamp negative values to zero after applying changes.
- **Trajectory Inconsistencies**: Some steps in retrieved skills show conflicting rules (e.g., step 6 in H19), but the core rule for V1 LOW (A increases by 1) is consistent with the majority of evidence.

Current observations and environment feedback always override this skill.