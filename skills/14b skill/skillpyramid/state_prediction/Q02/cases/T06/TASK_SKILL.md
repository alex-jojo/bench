# Queue Rearrangement for K2 (G) - SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (which inspects color G) when the two green cards are in a SPLIT configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the positions of both green cards in the current queue.
2. Confirm the branch is SPLIT (one green in left half, one in right half).
3. Apply the K2-SPLIT rule: move the green card from the right half to position 3, and the green card from the left half to position 6.
4. Reconstruct the new queue with these two greens swapped and other cards unchanged.

## Retrieved Lessons
- From **state-prediction-q02-h07**: When K2 is pressed with G in SPLIT case, the green card from the right half moves to position 3, and the green card from the left half moves to position 6.
- From **color-branch-rearrangement-strategy**: Branch identification (SPLIT) must precede applying the key-specific permutation rule.

## Execution Checklist
1. **Identify Green Cards**: Locate the positions of the two green cards in the current queue.
   - Current queue: [R36, B29, G54, R24, B92, G82]
   - Green cards at positions 3 (G54) and 6 (G82).
2. **Determine Branch**: Confirm one green is in positions 1-3 (left half) and one in 4-6 (right half). This matches the SPLIT case.
3. **Apply K2-SPLIT Rule**: 
   - Move G82 (position 6) to position 3.
   - Move G54 (position 3) to position 6.
4. **Reconstruct Queue**:
   - Positions 1-2 remain unchanged: [R36, B29].
   - Position 3 becomes G82.
   - Positions 4-5 remain unchanged: [R24, B92].
   - Position 6 becomes G54.

## Cautions
- This rule applies only to the SPLIT case for K2/G. Behavior for other branches (BOTH_LEFT, BOTH_RIGHT) requires separate rules.
- The rule assumes no other card movements beyond swapping the two green cards. Verify that other cards remain in their original positions.
- If the green cards are not in SPLIT configuration, this rule does not apply.

Current observations and environment feedback always override this skill.