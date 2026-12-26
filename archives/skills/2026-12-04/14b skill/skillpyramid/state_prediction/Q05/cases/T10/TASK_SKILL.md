# Color-Based Queue Prediction for K2 (R) - BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (which inspects color R) when both R cards are in the right half (positions 4-6) of the queue.

## Possible Strategies
Apply the pre-defined rearrangement rule for K2 (R) in the BOTH_RIGHT case: swap positions 2 and 4 of the queue.

## Retrieved Lessons
- **color-based-conditional-card-rearrangement**: Establishes that K2 acts on R cards based on their spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q05-h06**: Confirms that pressing K2 with R cards in BOTH_RIGHT swaps positions 2 and 4 (e.g., before: `[B97, B77, G35, G12, R40, R20]` → after: `[B97, G12, G35, B77, R40, R20]`).

## Execution Checklist
1. **Identify R cards**: Locate the two R cards in the current queue.
   - Current queue: `[B41, G64, B15, R5, R94, G75]`
   - R cards: R5 (position 4), R94 (position 5)
2. **Validate position case**: Confirm both R cards are in positions 4-6 (BOTH_RIGHT).
   - R5 (position 4), R94 (position 5) → valid.
3. **Apply K2 rule for BOTH_RIGHT**: Swap positions 2 and 4.
   - Position 2: G64 → moves to position 4
   - Position 4: R5 → moves to position 2
4. **Predict final queue**:
   - Result: `[B41, R5, B15, G64, R94, G75]`

## Cautions
- Rearrangement rules may vary by instance; this prediction is specific to the observed patterns in `state-prediction-q05-h06`.
- Ensure the position case (BOTH_RIGHT) is validated before applying the rule.
- No explicit rules provided for K2's effect in other configurations (e.g., SPLIT or BOTH_LEFT).

Current observations and environment feedback always override this skill.