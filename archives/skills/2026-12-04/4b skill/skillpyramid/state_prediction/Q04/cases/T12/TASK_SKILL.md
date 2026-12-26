# Key-Color Queue Rearrangement for K2 (G) with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (G) with SPLIT case by rearranging the two G cards based on their initial positions.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Determine their positions: one in the first half (positions 1–3), one in the second half (positions 4–6).
3. Apply the SPLIT rule: move the right G card (second half) to the front, and the left G card (first half) to the position after the front.

## Retrieved Lessons
- **K2 (G) SPLIT rule**: Move the right G card to the front and the left G card to the position after the front (state-prediction-q04-h02).
- **Case-specific positioning**: SPLIT requires swapping cards between halves (state-prediction-q04-h07).
- **Color-specific swaps**: Key presses always swap the two cards of the inspected color (state-prediction-q04-h08).

## Execution Checklist
1. **Locate G cards**: Check the current queue for two G cards.
   - Current queue: G45 (position 1), G34 (position 4).
2. **Apply SPLIT rule**:
   - Move G34 (right G, position 4) to the front (position 1).
   - Move G45 (left G, position 1) to position 5.
3. **Rearrange the queue**:
   - New queue: G34, R64, B95, B37, G45, R89.

## Cautions
- Ensure the SPLIT rule is consistently applied (right G to front, left G to position after front).
- Verify that the action adheres to the budget constraints and does not exceed the allowed number of presses.
- If the queue changes unpredictably between presses, re-evaluate the case type and rule application.