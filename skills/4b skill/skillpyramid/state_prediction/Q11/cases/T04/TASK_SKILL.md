# Key-Driven Queue Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color R and case BOTH_LEFT on the given initial queue.

## Possible Strategies
1. **Identify the color's cards**: Locate both instances of the pressed key's color (R) in the current queue.
2. **Determine the positional case**: Confirm the cards are in BOTH_LEFT (positions 1–3).
3. **Apply color-specific rules**: For K1 (R) with BOTH_LEFT, move the two red cards to the right half by swapping them with the cards in positions 4 and 5.
4. **Generate the next state**: Rearrange the queue based on the rule and verify the result.

## Retrieved Lessons
- **K1 (R) - BOTH_LEFT**: When both red cards are in the left half, they are moved to the right half by swapping with the cards in positions 4 and 5 (as per state-prediction-q11-h11).
- **Queue ID Consistency**: The queue maintains the same six card IDs, only positions change (state-prediction-q11-h06).

## Execution Checklist
- **Locate Red Cards**: Identify positions 1 (R6) and 3 (R23) in the initial queue.
- **Apply Rule**: Swap R6 (pos 1) with G12 (pos 4), and R23 (pos 3) with G41 (pos 5).
- **Generate Next State**: Resulting queue: [G12, B22, G41, R6, R23, B52].

## Cautions
- **Rule Consistency**: Ensure the rearrangement rule aligns with observed patterns (e.g., K1's BOTH_LEFT rule moves cards to the right).
- **Card ID Preservation**: Only positions change; card IDs remain the same.
- **Budget Constraints**: Pressing K1 consumes one action, so verify the budget allows this step.
- **Unresolved Cases**: If the rule for K1 in BOTH_LEFT is ambiguous, further evidence is needed (state-prediction-q11-h06).

Current observations and environment feedback always override this skill.