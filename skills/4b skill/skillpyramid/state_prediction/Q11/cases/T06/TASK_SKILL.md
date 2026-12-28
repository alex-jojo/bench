# Key-Driven Queue Rearrangement for K1 (Red) with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Red) with SPLIT case, moving the left Red card to position 3 and leaving the right Red card in position 6.

## Possible Strategies
1. Identify the two Red cards in the current queue.
2. Check their positions: one in the first half (1-3), one in the second half (4-6).
3. Apply the SPLIT rule for K1: move the left Red card to position 3, keep the right Red card in position 6.
4. Rearrange the queue accordingly.

## Retrieved Lessons
- **K1 (Red) SPLIT rule**: Move the left Red card to position 3 (state-prediction-q11-h07).
- **Color-specific rearrangement**: Align Red cards in the same half (state-prediction-q11-h11).
- **Positional case handling**: SPLIT requires swapping cards between halves (key-driven-queue-rearrangement-framework).

## Execution Checklist
1. **Identify Red cards**: Locate R36 (position 1) and R42 (position 6).
2. **Confirm SPLIT case**: One Red card in first half (1-3), one in second half (4-6).
3. **Apply K1 SPLIT rule**: 
   - Move R36 (position 1) to position 3.
   - Leave R42 (position 6) unchanged.
4. **Generate new queue**: 
   - New order: [G96, B30, R36, G46, B70, R42].

## Cautions
- Ensure the same key and case use consistent rules (e.g., SPLIT for K1 always moves left card to position 3).
- Verify the six-card constraint and color duplication rules are maintained.
- If the target state is not reached, continue applying rules until budget is exhausted or the goal is achieved.

Current observations and environment feedback always override this skill.