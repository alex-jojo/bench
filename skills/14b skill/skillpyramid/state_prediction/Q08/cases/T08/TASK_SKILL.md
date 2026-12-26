# Queue Transformation Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (which inspects color R) when both R cards are in the left half (positions 1-3) of the queue.

## Possible Strategies
Apply the pre-defined rearrangement rule for K2 with the BOTH_LEFT branch. Based on instance-specific rules observed in similar cases, the transformation may involve swapping or repositioning the R cards while maintaining the overall queue structure.

## Retrieved Lessons
- **key-branch-rearrangement-framework-for-queue-transformation**: Provides the abstract framework for deterministic transformations based on key-color and position case.
- **state-prediction-q08-h03**: Indicates that K2's BOTH_RIGHT case swaps positions 3 and 5, but the BOTH_LEFT case is untested.
- **state-prediction-q08-h10**: Shows that K2's BOTH_RIGHT case swaps positions 3 and 5, but no explicit rule is given for the BOTH_LEFT case.

## Execution Checklist
1. Confirm the target color for K2 is R.
2. Verify both R cards are in positions 1-3 (BOTH_LEFT).
3. Apply the rearrangement rule specific to K2 and BOTH_LEFT:
   - If no explicit rule exists, consider that the queue might remain unchanged (as seen in some untested cases).
   - If a rule exists, apply the position mapping (e.g., swap positions 1 and 3, or move R cards to specific positions).

## Cautions
- The exact rule for K2 with BOTH_LEFT is not explicitly documented in the retrieved skills and may require additional validation.
- Assume the same key and case always use the same rearrangement rule, but ensure consistency with observed behavior.
- If no rule is found, the queue might remain unchanged, but this should be treated as a provisional assumption.

Current observations and environment feedback always override this skill.