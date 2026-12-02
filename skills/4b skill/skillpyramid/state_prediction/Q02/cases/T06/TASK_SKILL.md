# Key-Color Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K2) with a specific color (G) and case (SPLIT), rearranging the two cards of the inspected color based on their positions.

## Possible Strategies
1. Identify the two cards of the inspected color (G) in the current queue.
2. Determine their positions relative to the case (SPLIT: one in each half).
3. Apply the rearrangement rule for SPLIT (swap the two cards to balance their positions across the halves).
4. Generate the predicted queue state after the rearrangement.

## Retrieved Lessons
- **Key-Color Position-Based Rearrangement**: Rearranged two cards of the inspected color based on their positions (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **State-Prediction-Q02-H03**: For SPLIT, move the two cards to middle positions (positions 3 and 5) to balance their split.
- **State-Prediction-Q02-H19**: Swapping cards of the inspected color based on their initial positions (split, left, right).

## Execution Checklist
1. **Identify the color**: K2 corresponds to color G.
2. **Locate the two G cards**: In the initial queue [R36, B29, G54, R24, B92, G82], the G cards are at positions 3 (G54) and 6 (G82).
3. **Determine the case**: One G card is in the left half (position 3), the other in the right half (position 6) → SPLIT.
4. **Apply the SPLIT rule**: Swap the two G cards to positions 3 and 5 (middle of the queue).
5. **Generate the predicted queue**: 
   - G54 remains at position 3.
   - G82 moves to position 5.
   - Other cards adjust to maintain the six-card ID sequence: [R36, B29, G54, R24, G82, B92].

## Cautions
- The exact movement for SPLIT may vary depending on the environment's implementation. Always verify the result against the current observation.
- The action must be performed within the budget, even if the queue remains unchanged.
- The same key and case (e.g., K2 with G cards) always use the same rearrangement rule based on the positions of the color's cards.