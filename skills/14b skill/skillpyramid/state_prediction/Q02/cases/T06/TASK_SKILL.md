# Queue Prediction After K2 Press (G Split Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue state after pressing K2 when the inspected color (G) is in a SPLIT configuration (one card in positions 1–3, one in 4–6).

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm they are in SPLIT configuration (positions 3 and 6 in this case).
3. Apply the inferred rearrangement rule for K2/G/SPLIT from observed patterns in related skills.
4. Compute the new queue state based on the rule.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: General framework for conditional swaps based on color distribution and position halves.
- **conditional-color-based-card-rearrangement-strategy**: High-level guidance for selecting rules based on color and configuration.
- **state-prediction-q02-h10**: Indicates K2/G/SPLIT behavior is untested but may involve position swaps.
- **state-prediction-q02-h04/h06**: Suggests split cases involve moving one card to the opposite half and swapping positions.

## Execution Checklist
1. **Locate G cards**: Identify positions of both G cards (G54 at position 3, G82 at position 6).
2. **Verify SPLIT case**: Confirm one G is in left half (positions 1–3) and one in right half (positions 4–6).
3. **Apply inferred rule**: Based on similar patterns (e.g., K1/SPLIT swaps positions 1 and 4), assume K2/SPLIT swaps G cards between their current positions (3 and 6).
4. **Compute new queue**: Swap G54 and G82 positions to produce [R36, B29, G82, R24, B92, G54].

## Cautions
- No explicit rule for K2/G/SPLIT is documented in retrieved skills; this prediction relies on pattern inference.
- Rearrangement rules may vary by instance, and untested configurations (like SPLIT for K2) could yield unexpected results.
- Always validate against environment feedback if available.

Current observations and environment feedback always override this skill.