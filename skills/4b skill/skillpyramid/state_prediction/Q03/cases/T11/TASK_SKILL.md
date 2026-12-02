# Predict K3 Split Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with SPLIT case, based on color-specific rearrangement rules.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Determine their positions relative to the split boundary (positions 1-3 vs 4-6).
3. Apply the SPLIT case rule: move the left B card to the front (position 1) and keep the right B card in its position.
4. Output the predicted queue after rearrangement.

## Retrieved Lessons
- **color-based-card-rearrangement**: Color-driven rules for rearranging cards based on key presses and positional cases.
- **state-prediction-q03-h19**: SPLIT case rule for K3 (B) involves moving the left B card to the front.
- **state-prediction-q03-h12**: SPLIT case requires moving the left B card to the front (position 1) and the right B card remains in its position.

## Execution Checklist
1. **Locate B cards**: Identify both B cards in the current queue.
   - Current queue: R27 G45 B55 R55 G99 B12.
   - B cards are at positions 3 (B55) and 6 (B12).

2. **Determine positions**:
   - B55 is in the left half (position 3).
   - B12 is in the right half (position 6).

3. **Apply SPLIT rule**:
   - Move the left B card (B55) to the front (position 1).
   - Keep the right B card (B12) in its position (position 6).

4. **Predict queue**:
   - Rearranged queue: [B55, R27, G45, R55, G99, B12].

## Cautions
- The exact rearrangement depends on the current state of the queue.
- SPLIT case requires moving the left B card to the front (position 1) and the right B card remains in its position.
- Verify color assignments match inspection_colors (K3 → B).
- The predicted queue is based on observed patterns and may vary if the environment has untested edge cases.