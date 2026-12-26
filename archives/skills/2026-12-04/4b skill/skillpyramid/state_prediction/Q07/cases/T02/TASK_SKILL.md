# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color R) with position case BOTH_RIGHT, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the current queue.
2. Verify their positions (BOTH_RIGHT: both in positions 4–6).
3. Apply K2's BOTH_RIGHT rearrangement rule (swap R cards to positions 2 and 4).
4. Generate the updated queue state.

## Retrieved Lessons
- **key-press-color-position-adjustment**: Defines color-specific rearrangement rules for K2 (R) in BOTH_RIGHT case.
- **state-prediction-q07-h15**: Maps color-position cases to rearrangement logic.
- **state-prediction-q07-h11**: Emphasizes consistency in applying color-specific rules.

## Execution Checklist
1. **Locate R cards**: Identify both R cards in the current queue (R61 at position 4, R34 at position 6).
2. **Verify position case**: Confirm both R cards are in positions 4–6 (BOTH_RIGHT).
3. **Apply rearrangement rule**: Swap R cards to positions 2 and 4 (K2's BOTH_RIGHT rule).
4. **Generate predicted queue**: Rearrange the queue to [G45, R61, G63, R34, B59, B33].

## Cautions
- Ensure the position case (BOTH_RIGHT) matches the current queue state.
- Color-specific rules (e.g., K2's BOTH_RIGHT rule) must be applied consistently.
- If the queue changes unexpectedly, re-evaluate the position case and rules.
- Current observations and environment feedback always override this skill.