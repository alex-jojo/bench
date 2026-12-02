# Color-Driven Card Rearrangement Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (G) with BOTH_LEFT case by rearranging G cards based on their positions and color-specific rules.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Verify their positions (BOTH_LEFT).
3. Apply the color-specific rule for BOTH_LEFT case (swap to right half, reverse order).
4. Predict the resulting queue state.

## Retrieved Lessons
- **color-driven-card-rearrangement-based-on-color-and-position**: Rearrangement rules depend on color and positional case (BOTH_LEFT/BOTH_RIGHT/SPLIT).
- **state-prediction-q11-h01**: BOTH_LEFT cards are swapped to the right half, reversing their order.
- **state-prediction-q11-h10**: K2 (G) swaps cards when split, but for BOTH_LEFT, cards are moved to right half.

## Execution Checklist
1. **Identify G cards**: Current queue is [R59, G45, G92, B94, R30, B36]. G cards are at positions 2 and 3 (BOTH_LEFT).
2. **Apply BOTH_LEFT rule**: Move G cards to right half (positions 4-6), reverse their order.
3. **Predict new queue**: 
   - Original right half: B94 (4), R30 (5), B36 (6).
   - Swap G cards with right half cards: G92 (4), G45 (5), B36 (6).
   - New queue: [R59, B94, R30, G92, G45, B36].

## Cautions
- Action costs budget even if queue remains unchanged.
- Same key/case uses consistent rearrangement rule.
- Conflicting rules between skills may require further clarification.