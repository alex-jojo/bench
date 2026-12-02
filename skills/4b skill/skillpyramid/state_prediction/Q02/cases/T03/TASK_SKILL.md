# Key-Color Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rearranges two cards of the inspected color (B, G, or R) based on their positions in the queue when a key (K1, K2, or K3) is pressed.

## Possible Strategies
1. Identify the color of the pressed key (B, G, or R) using the inspection_colors map.
2. Locate the two cards of the inspected color in the current queue.
3. Determine their positions to classify the case (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
4. Apply the rearrangement rule based on the case:
   - **BOTH_LEFT**: Move the two cards to the left half (positions 1–3), swapping or reordering them.
   - **BOTH_RIGHT**: Move the two cards to the right half (positions 4–6), swapping or reordering them.
   - **SPLIT**: Swap the two cards to balance their positions across the halves.
5. Execute the rearrangement, ensuring the same key and case (e.g., K2 with G cards) always use the same rule.

## Retrieved Lessons
- **key-color-position-based-rearrangement**: Rearranges two cards of the inspected color based on their positions when a key is pressed.
- **state-prediction-q02-h03**: For K2 (G) with BOTH_RIGHT, swap the two G cards in the right half.
- **state-prediction-q02-h19**: When both G cards are in the right half, they are moved to positions 4–6 (no change in this case).

## Execution Checklist
1. **Map key to color**: K2 → G.
2. **Locate G cards**: G8 (position 4), G96 (position 5).
3. **Determine case**: Both G cards are in positions 4–6 → **BOTH_RIGHT**.
4. **Apply rule**: Swap the two G cards in the right half.
5. **Output queue**: R49 B49 R68 G96 G8 B84.

## Cautions
- Assumes the same rearrangement rule applies for identical key-case combinations.
- Does not account for dynamic state changes outside the specified constraints.
- The action costs one action even if the queue remains unchanged.