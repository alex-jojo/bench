# Queue Rearrangement for K1-SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (which inspects blue cards) when the blue cards are in a SPLIT configuration (one in left half, one in right half).

## Possible Strategies
Apply the K1-specific permutation rule for SPLIT branch configuration, which involves a left rotation of the entire queue by one position.

## Retrieved Lessons
- **color-branch-rearrangement**: Provides foundational logic for identifying branch types and applying key-specific permutations.
- **state-prediction-q05-h14**: Demonstrates that K1-SPLIT triggers a left rotation by one position.
- **state-prediction-q05-h03**: Confirms the use of base skill logic for K1-SPLIT cases.

## Execution Checklist
1. **Identify blue cards**: Locate both blue cards in the current queue.
2. **Confirm SPLIT case**: Verify one blue card is in positions 1-3 and the other in 4-6.
3. **Apply K1-SPLIT rule**: Execute a left rotation of the entire queue by one position.
4. **Generate new queue**: Reorder the queue based on the rotation.

## Cautions
- Assumes the rule for K1-SPLIT is a left rotation by one position (as per state-prediction-q05-h14).
- If a rule table is available, it should be used instead of this assumed behavior.
- Does not handle edge cases where the branch type cannot be determined.

Current observations and environment feedback always override this skill.