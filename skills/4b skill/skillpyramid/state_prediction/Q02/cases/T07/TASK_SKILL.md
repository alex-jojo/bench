# Key-Color Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rearranges two cards of the inspected color (B, G, or R) based on their positions in the queue when a key (K1, K2, or K3) is pressed.

## Possible Strategies
1. Identify the color of the pressed key (B, G, or R).
2. Locate the two cards of the inspected color in the queue.
3. Determine their positions relative to the case (BOTH_LEFT, SPLIT, BOTH_RIGHT).
4. Apply the rearrangement rule based on the positions:
   - **BOTH_LEFT**: Move the two cards to the left half (positions 1–3).
   - **SPLIT**: Swap the two cards to balance their positions across the halves (e.g., move one to the left half and one to the right half).
   - **BOTH_RIGHT**: Move the two cards to the right half (positions 4–6).
5. Execute the rearrangement, ensuring the same key and case (e.g., K1 with B cards) always use the same rule.

## Retrieved Lessons
- **Key-Color Position-Based Rearrangement**: Rearranges two cards of the inspected color based on their positions when a key is pressed.
- **State-Prediction-Q02-H03**: SPLIT cases involve swapping cards to balance their positions across the halves.
- **State-Prediction-Q02-H19**: For K1 (B) with SPLIT, cards are swapped to middle positions (positions 3–5).

## Execution Checklist
1. **Identify the color**: K1 corresponds to color B.
2. **Locate the two B cards**: In the initial queue, B3 is at position 3, and B59 is at position 6.
3. **Determine the case**: One card is in the left half (position 3), and the other is in the right half (position 6) → **SPLIT**.
4. **Apply the SPLIT rule**: Swap the two B cards to balance their positions. Move B3 (position 3) to position 4, and B59 (position 6) to position 5.
5. **Predict the new queue**: After rearrangement, the queue becomes:
   - Position 1: R39
   - Position 2: G22
   - Position 3: G45
   - Position 4: B3
   - Position 5: B59
   - Position 6: R42

## Cautions
- The same key and case (e.g., K1 with B cards) always use the same rearrangement rule.
- The action must be performed within the budget, even if the queue remains unchanged.
- The rearrangement rules must align with the observed patterns across all lower-level skills.
- The final queue must match the goal state if the target is reached.