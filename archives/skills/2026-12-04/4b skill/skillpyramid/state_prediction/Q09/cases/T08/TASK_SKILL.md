# Predict G Color Split Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) with a SPLIT position case, based on color-specific rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Determine their positional case (SPLIT: one in left half, one in right half).
3. Apply the SPLIT rule for K3 (G): move both G cards to the left half.
4. Predict the resulting queue state after rearrangement.

## Retrieved Lessons
- **Key-driven color-position rearrangement**: When split, G cards are moved to the left half.
- **State-prediction-q09-h09**: SPLIT case for K3 (G) results in both cards moving to the left.
- **State-prediction-q09-h07**: Split cases for K3 involve moving both cards to the left.

## Execution Checklist
1. **Locate G cards**: Identify positions of G13 (position 3) and G84 (position 6).
2. **Confirm SPLIT case**: One card in left half (position 3), one in right half (position 6).
3. **Apply SPLIT rule**: Move G84 (right half) to left half. Adjust other cards to maintain queue order.
4. **Predict queue**: G84 moves to position 2, pushing R94 (position 2) to position 3. G13 remains in position 3.

## Cautions
- Assumes consistent rearrangement rules for same key/case combinations.
- No action space commands available for execution.
- Final queue must have both G cards in left half (positions 1–3).