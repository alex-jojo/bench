# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color R inspection and BOTH_RIGHT case, applying the rearrangement rules for color-specific positional branching.

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Confirm their positions fall within the RIGHT_HALF (positions 4–6).
3. Apply the BOTH_RIGHT rearrangement rule for K3, which swaps the R cards between halves.
4. Generate the new queue state after the press.

## Retrieved Lessons
- **color-position-branching-key-rearrangement**: Positional branching logic for determining rearrangement rules.
- **state-prediction-q10-h18**: K3 (R) rearrangement rule: swap R cards between left and right halves when pressed.

## Execution Checklist
1. **Locate R cards**: Check the current queue for both R cards. In the given queue, R63 (position 4) and R84 (position 5) are the R cards.
2. **Confirm case**: Both R cards are in positions 4–6 (RIGHT_HALF), matching the BOTH_RIGHT case.
3. **Apply rule**: Press K3, swapping the R cards between halves. Since both are in the right half, they move to the left half (positions 1–3).
4. **Generate new queue**: The R cards (R63 and R84) move to positions 1 and 2, resulting in the new queue: [R63, R84, G78, B60, B27, G1].

## Cautions
- The press may leave the queue unchanged if the rearrangement rule does not alter the state, but it still consumes one action budget.
- Ensure the case (BOTH_RIGHT) matches the actual positions of the color cards.
- The rule for K3 in BOTH_RIGHT is to swap R cards between halves, not to leave them in place.