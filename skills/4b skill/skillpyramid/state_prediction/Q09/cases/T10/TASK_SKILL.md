# Color-Based Key Rearrangement for Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color R in a SPLIT case, where one R card is in the left half (positions 1-3) and one in the right half (positions 4-6).

## Possible Strategies
1. Identify the color associated with K1 (R).
2. Locate both R cards in the current queue.
3. Determine the case is SPLIT (one R in each half).
4. Apply the rule to move the left R card to the right half.
5. Generate the next state by rearranging the queue.

## Retrieved Lessons
- **K1 (R) in SPLIT**: Move the left R card to the right half (positions 4-6) while keeping the right R card in place. This is derived from observed trajectories where K1's split case rearranged the left R to the right half.
- **Queue integrity**: Ensure the queue remains six distinct cards after rearrangement.

## Execution Checklist
1. **Confirm key color**: K1 maps to R.
2. **Locate R cards**: Current queue has R96 (position 1) and R66 (position 4).
3. **Determine case**: SPLIT (one R in left half, one in right).
4. **Apply rule**: Move the left R (R96) to the right half (position 4), swapping with the existing R66 (position 4) to position 5. The right R (R66) moves to position 5, and the left R (R96) moves to position 4.
5. **Generate next state**: The queue becomes [B84, B40, G37, R96, R66, G4].

## Cautions
- This rule assumes the left R is in the left half and the right R is in the right half. If card positions change unexpectedly, the rule may fail.
- The terminal reward depends on whether the target state is reached within the budget.
- Further testing is needed for other cases (BOTH_LEFT, BOTH_RIGHT) not covered by this skill.