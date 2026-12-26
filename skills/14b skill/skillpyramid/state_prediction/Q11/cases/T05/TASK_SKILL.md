# Queue Prediction for K3 Press with Split Blue Cards

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the inspected color (B) has cards in split positions (one in left half, one in right half).

## Possible Strategies
1. Locate both blue cards in the current queue
2. Confirm they are in split positions (one in 1-3, one in 4-6)
3. Apply the K3/SPLIT permutation rule from state-prediction-q11-h05: [1,3,4,5,6,2]
4. Generate the new queue order by rearranging cards according to this pattern

## Retrieved Lessons
- From **state-prediction-q11-h05**: K3/SPLIT uses the permutation pattern [1,3,4,5,6,2], which rearranges the queue by taking positions 1,3,4,5,6,2 from the original queue.
- From **state-prediction-q11-h02**: Confirmed that K3/SPLIT involves rearranging cards based on their positions relative to the split case.
- From **q11-key-branch-permutation-logic**: Emphasized the importance of applying key-specific permutation rules based on branch classification.

## Execution Checklist
1. **Current Queue**: [B39, G5, R58, R87, B87, G48]
2. **Identify Blue Cards**: B39 (position 1), B87 (position 5)
3. **Confirm Split Case**: B39 in left half (positions 1-3), B87 in right half (positions 4-6)
4. **Apply K3/SPLIT Rule**: Use the [1,3,4,5,6,2] permutation pattern
   - New position 1: Original position 1 → B39
   - New position 2: Original position 3 → R58
   - New position 3: Original position 4 → R87
   - New position 4: Original position 5 → B87
   - New position 5: Original position 6 → G48
   - New position 6: Original position 2 → G5
5. **Resulting Queue**: [B39, R58, R87, B87, G48, G5]

## Cautions
- This prediction assumes the K3/SPLIT rule from state-prediction-q11-h05 is valid for this scenario.
- If the environment feedback indicates a different rule, this skill should be updated accordingly.
- Ensure that the branch classification (SPLIT) is correctly identified before applying the rule.

Current observations and environment feedback always override this skill.