# Predict K2 Right Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with BOTH_RIGHT case, applying color-based rearrangement rules.

## Possible Strategies
1. Identify the positions of the two Red (R) cards in the current queue.
2. Apply the rearrangement rule for K2 (R) in BOTH_RIGHT case.
3. Generate the next_state by swapping the two R cards if they are in the right half (positions 4-6).

## Retrieved Lessons
- **color-based-queue-manipulation**: Use the color inspection (K2-R) and branch (BOTH_RIGHT) to determine rearrangement.
- **key-press-rearrangement-color-queue-pattern**: Apply the rule for K2 (R) in BOTH_RIGHT case.
- **state-prediction-q03-h09**: Confirm that swapping R cards in BOTH_RIGHT case involves exchanging their positions.

## Execution Checklist
1. **Identify R cards**: Check positions of R70 (position 5) and R65 (position 6).
2. **Apply rule**: Since both R cards are in positions 4-6 (BOTH_RIGHT), swap their positions.
3. **Generate next_state**: Rearrange the queue by swapping R70 and R65.

## Cautions
- Assumes consistent rule application across key presses.
- Verifies color positions before rearrangement.
- Current observations and environment feedback always override this skill.