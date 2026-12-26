# Predict Queue After K2 Press (BOTH_RIGHT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Queue-state prediction for instance Q06 when pressing K2 (inspects blue) with the branch case BOTH_RIGHT (both blue cards in positions 4-6).

## Possible Strategies
Apply the branch-specific permutation rule for K2-BOTH_RIGHT derived from Q06 trajectory H10: [1, 6, 3, 4, 5, 2]. This rearrangement preserves positions 1, 3, 4, and 5 while swapping positions 2 and 6.

## Retrieved Lessons
- key-color-branch-rearrangement-rules: Establishes the framework for conditional permutations based on key, color, and branch.
- state-prediction-q06-h10: Confirms the [1, 6, 3, 4, 5, 2] permutation for K2-BOTH_RIGHT, as observed in step 2 of trajectory H10.

## Execution Checklist
1. Confirm the branch classification: Both blue cards (B93, B70) are in positions 4-6 (BOTH_RIGHT).
2. Apply the K2-BOTH_RIGHT permutation rule: 
   - Position 1 → Position 1
   - Position 6 → Position 2
   - Position 3 → Position 3
   - Position 4 → Position 4
   - Position 5 → Position 5
   - Position 2 → Position 6
3. Construct the new queue using the permutation order [1, 6, 3, 4, 5, 2].

## Cautions
- This rule is specific to Q06 and may not generalize to other instances.
- No explicit rule exists for K2-BOTH_RIGHT in some retrieved skills (e.g., h13), but H10 provides direct evidence.
- If the branch classification changes (e.g., becomes SPLIT), this rule would no longer apply.

Current observations and environment feedback always override this skill.