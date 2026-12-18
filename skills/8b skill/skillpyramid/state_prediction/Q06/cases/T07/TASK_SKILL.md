# Predict K1 Rearrangement for Green (BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) when both G cards are in the right half (positions 4–6).

## Possible Strategies
1. **Identify G positions**: Confirm both G cards are in positions 4–6.
2. **Apply BOTH_RIGHT rule**: Swap the first G card (leftmost in right half) with position 1.
3. **Generate next_state**: Reorder the queue based on the swap.

## Retrieved Lessons
- **K1 BOTH_RIGHT rule**: The first G card (leftmost in right half) swaps with position 1 (from state-prediction-q06-h15).
- **Position validation**: Ensure both G cards are in positions 4–6 before applying the rule (from card-rearrangement-by-color-and-position-cases).

## Execution Checklist
- **Verify G positions**: Confirm G cards are at positions 5 and 6 in the current queue.
- **Execute swap**: Exchange the G card at position 5 with the card at position 1.
- **Output result**: Provide the new queue state after the swap.

## Cautions
- **Position dependency**: The rule assumes both G cards are in the right half; invalidates if positions differ.
- **No generalization**: This rule is specific to BOTH_RIGHT cases for K1; other cases require different handling.

Current observations and environment feedback always override this skill.