# Color-Driven Card Rearrangement for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Red) with SPLIT case by swapping the two Red cards in the queue.

## Possible Strategies
1. Identify the positions of the two Red cards in the current queue.
2. Confirm the case is SPLIT (one Red card in the left half, one in the right half).
3. Apply the SPLIT rule for K1: swap the two Red cards' positions.
4. Generate the new queue state based on the swap.

## Retrieved Lessons
- **color-driven-card-rearrangement**: General framework for color-specific repositioning based on key-activated branch rules.
- **state-prediction-q04-h05**: K1 (R) in SPLIT case swaps the second and fourth cards (positions 2 and 4).
- **state-prediction-q04-h14**: K1 (R) in SPLIT swaps the two Red cards with G cards in positions 2–5, but this is context-dependent.
- **state-prediction-q04-h19**: K1 in SPLIT moves the right Red card to the right end, but this conflicts with other rules.

## Execution Checklist
1. **Locate Red cards**: Check positions of both Red cards in the current queue.
   - Current queue: G77 (1), G73 (2), R25 (3), R10 (4), B75 (5), B38 (6).
   - Red cards at positions 3 (R25) and 4 (R10) → SPLIT case.
2. **Apply SPLIT rule for K1**: Swap the two Red cards (positions 3 and 4).
   - New positions: R10 (3), R25 (4).
3. **Generate new queue**: 
   - Updated queue: G77, G73, R10, R25, B75, B38.

## Cautions
- Assumes the SPLIT rule for K1 swaps the two Red cards. This is based on the framework and retrieved skills, but untested scenarios may require adjustments.
- If the Red cards are not in SPLIT case, no action is taken (as per the framework's constraints).
- The rule may vary depending on the specific trajectory (e.g., state-prediction-q04-h14 suggests swapping with G cards, but this is not explicitly confirmed here).

Current observations and environment feedback always override this skill.