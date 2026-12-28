# Key-Color Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generalize color-based card rearrangement logic across key presses (K1, K2, K3) based on position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key's color (G) and its two cards in the current queue.
2. Determine the position relationship (SPLIT) of the key's color cards.
3. Apply the rearrangement rule for SPLIT to other color cards (R and B).

## Retrieved Lessons
- **key-color-position-rearrangement**: Identifies key's color and case to apply rearrangement rules.
- **key-press-rearrangement**: Swaps other color's cards based on key's color position.
- **state-prediction-q07-h17**: Determines key press rules for rearranging other color cards.

## Execution Checklist
1. **Identify key's color**: K3 corresponds to color G.
2. **Locate G cards**: Positions 1 (G23) and 5 (G10) → SPLIT case.
3. **Determine other color cards**: R (positions 2, 4) and B (positions 3, 6).
4. **Apply SPLIT rule**: Swap other color's cards to adjacent positions in the right half (positions 4-6).
5. **Generate next_state**:
   - Move B at position 3 to 5.
   - Move R at position 2 to 4.
   - Move R at position 4 to 5.
   - Move B at position 6 to 6.
   - Final queue: [G23, R93, B30, R67, B82, R93].

## Cautions
- Ensure the key's color and case are correctly identified.
- Verify that other color's cards are swapped to adjacent positions in the right half.
- Current observations and environment feedback always override this skill.