# Queue Rearrangement for K2 (G) in BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (which inspects color G) when both G cards are in positions 4-6 (BOTH_RIGHT case).

## Possible Strategies
Apply the key-specific rule for K2 when G cards are in the right half. Based on observed patterns in state-prediction-q11-h02, pressing K2 in this scenario swaps the first two cards in the queue.

## Retrieved Lessons
- **color-rearrangement-key-schema**: Confirms that K2 (G) has distinct rules for different spatial distributions.
- **state-prediction-q11-h02**: Observed that when both G cards are in the right half (positions 4-6), pressing K2 swaps the first two cards in the queue.

## Execution Checklist
1. **Verify target color**: Confirm K2 corresponds to color G (from inspection_colors).
2. **Confirm position case**: Check that both G cards are in positions 4-6 (BOTH_RIGHT).
3. **Apply rule**: Swap the first two cards in the queue (positions 1 and 2).

## Cautions
- This rule is derived from state-prediction-q11-h02 and may not apply to untested scenarios.
- Ensure the position case is strictly BOTH_RIGHT (both G cards in positions 4-6) before applying the swap.
- No evidence exists for K2's behavior in other cases (SPLIT or BOTH_LEFT), so avoid assumptions.

Current observations and environment feedback always override this skill.