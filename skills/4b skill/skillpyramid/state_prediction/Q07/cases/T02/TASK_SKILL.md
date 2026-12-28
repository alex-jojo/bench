# Key-Press Rearrangement for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generalize color-based card rearrangement logic across key presses (K1, K2, K3) based on position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key's color (R) and its two cards in the queue.
2. Determine the position relationship (BOTH_RIGHT) of the key's color cards.
3. Swap the other color's (B) cards to the left half based on the key's color position.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges the other color's cards based on the key's color position.
- **key-color-position-rearrangement**: Identifies position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT) for color-based swaps.
- **state-prediction-q07-h17**: Applies key press rules for rearranging other color cards based on position.

## Execution Checklist
1. **Identify R cards**: Locate both R cards in the queue (positions 4 and 6).
2. **Confirm case**: Verify both R cards are in positions 4-6 (BOTH_RIGHT).
3. **Swap other color (B)**: Move B cards from positions 2 and 5 to the left half.
   - Swap B59 (position 5) with G63 (position 3).
4. **Form next_state**: Create the new queue with rearranged cards.

## Cautions
- Ensure accurate identification of R cards and their positions.
- Verify that the other color (B) is correctly swapped to the left half.
- Current observations and environment feedback always override this skill.