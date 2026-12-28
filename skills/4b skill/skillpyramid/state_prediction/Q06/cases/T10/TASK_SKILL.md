# Predict K3 Split Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K3 with SPLIT case by rearranging red (R) cards based on their positions.

## Possible Strategies
1. Identify both R cards in the current queue.
2. Determine their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
3. Apply the SPLIT rule for K3 (Red): move the red card in the first half (positions 1–3) to the second half (positions 4–6), and the red card in the second half (positions 4–6) to the end (position 6).

## Retrieved Lessons
- **card-rearrangement-based-on-branch**: Use position case logic (BOTH_LEFT, BOTH_RIGHT, SPLIT) to determine rearrangement rules.
- **state-prediction-q06-h12**: K3 (Red) SPLIT case requires moving first-half red card to second half and second-half red card to end.
- **state-prediction-q06-h15**: Apply standardized card rearrangement logic for key presses based on color and position cases.

## Execution Checklist
1. **Locate R cards**: Check current queue for both red cards.
   - Current queue: R33 (position 1), B13 (2), B67 (3), G66 (4), G91 (5), R55 (6).
   - R cards: R33 (position 1, first half), R55 (position 6, second half).

2. **Apply SPLIT rule for K3**:
   - Move R33 (position 1) to the second half (position 4).
   - Move R55 (position 6) to the end (position 6, no change).

3. **Generate new queue**:
   - New positions: B13 (1), B67 (2), G66 (3), R33 (4), G91 (5), R55 (6).

## Cautions
- Assumes consistent rule application for K3/SPLIT. If environment feedback contradicts expected outcome, adjust strategy.
- Ensure the queue maintains 6 distinct cards and exact position mapping for card swaps/moves.

Current observations and environment feedback always override this skill.