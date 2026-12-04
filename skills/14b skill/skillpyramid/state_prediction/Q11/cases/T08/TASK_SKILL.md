# Predict Queue After K1 Press (Split Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the queue state after pressing K1 (which inspects red cards) when the two red cards are in a SPLIT configuration (one in positions 1–3, one in positions 4–6).

## Possible Strategies
1. Identify the positions of both red cards in the current queue.
2. Confirm the SPLIT configuration (one red in left half, one in right half).
3. Apply the K1-specific rule for the SPLIT case: swap the first card with the third card (based on state-prediction-q11-h12).
4. Compute the resulting queue state.

## Retrieved Lessons
- **color-rearrangement-key-abstract-pattern**: Each key applies deterministic rules based on color distribution. K1's rule for SPLIT is consistent across instances.
- **state-prediction-q11-h12**: When K1 is pressed with red cards split, the first card is swapped with the third card (e.g., positions 1 ↔ 3).
- **queue-rearrangement-key-abstract-schema**: The transformation depends on the key and distribution case, with rules defined per combination.

## Execution Checklist
1. **Identify red cards**: Check the current queue for cards with color R.
2. **Verify SPLIT configuration**: Ensure one red card is in positions 1–3 and the other in 4–6.
3. **Apply K1 rule for SPLIT**: Swap the first card (position 1) with the third card (position 3).
4. **Compute new queue**: Update the queue based on the swap.

## Cautions
- The rule for K1 in the SPLIT case is inferred from limited examples (e.g., h12). Unobserved cases may behave differently.
- Do not assume rules for untested configurations (e.g., K1 with BOTH_LEFT or BOTH_RIGHT).
- The action may leave the queue unchanged if the rule results in no net movement, but this costs one action.

Current observations and environment feedback always override this skill.