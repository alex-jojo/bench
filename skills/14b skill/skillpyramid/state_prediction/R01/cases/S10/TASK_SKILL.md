# Track Toggle Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (CD) by applying rule-based edits based on the pre-press relationship state of the inspection pair CD.

## Possible Strategies
1. Analyze current tracks for CD connectivity
2. Classify relationship as indirect (C-B-D path exists)
3. Apply rule-based edit from action-relationship mapping (K2 + indirect = add AD)
4. Generate new track configuration with AD added

## Retrieved Lessons
- state-prediction-r01-h19: Toggle pattern for CD relationship state
- state-prediction-r01-h01: Track modification logic for K2/CD pair (adds AD for indirect)
- state-prediction-r01-h07: Specific track addition (AD) for K2/CD indirect

## Execution Checklist
1. Confirm current tracks: AC, AE, BC, BD, BE, CE, DE
2. Verify CD relationship is indirect (C-B-D path exists)
3. Apply rule: K2 + indirect → add AD
4. Update track map with AD added

## Cautions
- Rule table dependencies may require explicit mapping
- Environment-specific toggle patterns may vary
- Potential for non-local track modifications (e.g., AD addition)

Current observations and environment feedback always override this skill.