# Key-Driven Color-Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (blue) with a SPLIT positional case, where blue cards are split between the left and right halves.

## Possible Strategies
1. Identify the two blue cards in the current queue.
2. Determine their positions (B50 in left half, B63 in right half) → SPLIT case.
3. Apply the rule for SPLIT: move both blue cards to the left half.
4. Simulate the rearrangement based on the observed pattern from retrieved skills.

## Retrieved Lessons
- **SPLIT case**: Move both cards to the left half (positions 1–3) when split (state-prediction-q09-h07).
- **Consistent rule application**: Same key and case use the same rearrangement rule (key-driven-color-position-rearrangement).
- **Color-specific movement**: K2 (blue) affects only blue cards (state-prediction-q09-h09).

## Execution Checklist
1. **Identify blue cards**: B50 (position 2) and B63 (position 5).
2. **Determine positional case**: Split (one in left, one in right).
3. **Apply SPLIT rule**: Move both blue cards to the left half.
4. **Simulate rearrangement**: 
   - B63 (right) moves to left half (position 3).
   - B50 (left) remains in left half.
   - G45 (left) moves to right half (position 5).
5. **Generate predicted queue**: [R83, B50, B63, R58, G45, G19].

## Cautions
- Position case rules must be applied consistently for the same key and case.
- Rearrangement effects depend on current queue state and may involve swapping with existing cards.
- If the goal state is not reached, the action still costs one budget.