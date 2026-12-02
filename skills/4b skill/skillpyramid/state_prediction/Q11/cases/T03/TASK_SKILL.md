# Color-Driven Card Rearrangement Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To predict the queue state after pressing K2 (G) with the case set to BOTH_RIGHT by rearranging the two green cards based on their initial positions.

## Possible Strategies
1. Identify the color-assigned key (K2: G) and its associated color (G).
2. Check the positions of the two G cards in the current queue.
3. Apply the rearrangement rule for BOTH_RIGHT: swap the G cards with the cards immediately before them in the queue.
4. Simulate the key press effect on the queue.

## Retrieved Lessons
- **K2 (G) with BOTH_RIGHT**: Swap the two G cards with the cards immediately before them. This moves the G cards to the left half while preserving their order.
- **Case Consistency**: The same key and case (K2, G, BOTH_RIGHT) use consistent rearrangement rules.

## Execution Checklist
- **Identify G cards**: G50 (position 4) and G52 (position 6).
- **Determine case**: Both in positions 4–6 (BOTH_RIGHT).
- **Apply rule**: Swap G50 with position 3 (R64) and G52 with position 5 (R65).
- **Resulting queue**: B93, B44, G50, R64, G52, R65.

## Cautions
- Ensure the same rearrangement rule is applied consistently for the same key and case.
- Verify that the queue remains six cards after rearrangement.
- Pressing a key that leaves the queue unchanged still costs one action.