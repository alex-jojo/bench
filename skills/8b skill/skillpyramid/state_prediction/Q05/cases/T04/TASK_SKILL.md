# Predict Split Color Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K3) that inspects a color (G) with a split positional state (one card in each half).

## Possible Strategies
1. Identify both instances of the inspected color (G) in the current queue.
2. Confirm the positional state is SPLIT (one card in first half, one in second half).
3. Execute split-case rearrangement using standardized rules: swap the positions of the two cards (left card to right half, right card to left half).
4. Predict the resulting queue configuration after the action.

## Retrieved Lessons
- **color-position-rearrangement**: Standardized rules for split cases involve swapping cards between halves.
- **state-prediction-q05-h20**: Split cases require swapping cards between halves, with edge cases noted.
- **state-prediction-q05-h13**: Color-specific split configurations are rearranged to left and right halves.

## Execution Checklist
1. **Identify G cards**: In the current queue [R46, G54, R95, B14, B30, G1], the G cards are at positions 2 (G54) and 6 (G1).
2. **Confirm SPLIT state**: One card (G54) is in the first half (positions 1–3), and the other (G1) is in the second half (positions 4–6).
3. **Apply split-case rule**: Swap the positions of the two G cards:
   - Move G54 (position 2) to the right half (position 4).
   - Move G1 (position 6) to the left half (position 3).
4. **Predict new queue**: After rearrangement, the queue becomes [R46, R95, G1, G54, B30, B14].

## Cautions
- Assumes consistent behavior for the same key-color pair and positional state.
- May require verification for edge cases where movement rules deviate from standard swaps.
- Action costs one action regardless of queue change.