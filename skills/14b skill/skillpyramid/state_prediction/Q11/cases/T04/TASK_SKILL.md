# Queue Permutation After K1 Press (BOTH_LEFT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when both red cards are in the left half (positions 1–3) for the Q11 instance.

## Possible Strategies
1. Identify the two red cards in the current queue.
2. Confirm they are in positions 1–3 (BOTH_LEFT case).
3. Apply the K1/BOTH_LEFT permutation rule: swap positions 4 and 5.
4. Construct the new queue state by applying the swap.

## Retrieved Lessons
- **q11-key-branch-permutation-logic**: Permutation rules are key- and branch-specific; refer to lower-level skills for exact logic.
- **state-prediction-q11-h05**: K1/BOTH_LEFT case left the queue unchanged in one observed instance, but this may not be generalizable.
- **state-prediction-q11-h14**: Confirmed rule for K1/BOTH_LEFT: swap positions 4 and 5 when both red cards are in the left half.

## Execution Checklist
1. **Verify branch classification**: Confirm both red cards are in positions 1–3.
2. **Apply permutation rule**: Swap positions 4 and 5 in the current queue.
3. **Construct new state**: Maintain all other card positions unchanged.

## Cautions
- The rule for K1/BOTH_LEFT may vary depending on specific card positions or unobserved cases.
- Ensure the permutation rule is consistent with the instance's rule table.
- Avoid assuming the same rule applies to all K1/BOTH_LEFT scenarios without explicit evidence.

Current observations and environment feedback always override this skill.