# Card Rearrangement for K3 (Red) with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a SPLIT case, swapping red cards between halves based on color-specific rules.

## Possible Strategies
1. Identify both red cards in the current queue.
2. Verify their positions (one in first half, one in second half) for SPLIT case.
3. Apply the SPLIT rule: move the red card in the first half to the second half, and the red card in the second half to the end of the queue.
4. Generate the new queue state by rearranging cards accordingly.

## Retrieved Lessons
- **K3 (Red) SPLIT rule**: Move both red cards one position to the right. The card in the first half (positions 1–3) moves to the second half (positions 4–6), and the card in the second half (positions 4–6) moves to the end (position 6).
- **Consistency check**: Ensure the same rearrangement rule applies for identical key-color-branch combinations.
- **State validation**: Confirm the new queue state matches the expected rearrangement.

## Execution Checklist
1. **Locate red cards**: Check current queue for both red cards (R73 and R93 in this case).
2. **Verify positions**: Confirm one red card is in the first half (positions 1–3) and one in the second half (positions 4–6).
3. **Apply rearrangement**:
   - Move the first-half red card (R73) to position 4.
   - Move the second-half red card (R93) to position 6.
4. **Generate new queue**: Rearrange cards to form the new state: [G97, G27, B92, R73, B58, R93].
5. **Validate**: Ensure the queue has exactly two red cards and the rearrangement aligns with the SPLIT rule.

## Cautions
- **Invalid case**: If red cards are not split (both in first or second half), the SPLIT rule does not apply. The action may be invalid or require alternative logic.
- **Position mapping**: Ensure exact position swaps are applied to maintain 6 distinct cards.
- **Environment feedback**: Current observations may override this skill if the actual queue state differs.

Current observations and environment feedback always override this skill.