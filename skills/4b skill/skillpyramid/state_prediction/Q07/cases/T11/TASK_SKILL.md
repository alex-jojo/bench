# Key-Color Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generalize color-based card rearrangement logic across key presses (K1, K2, K3) based on position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key's color (G) and its position case (BOTH_RIGHT).
2. Locate the other color's cards (B and R) in the current queue.
3. Apply the rearrangement rule for BOTH_RIGHT: swap the other color's cards to the left half.
4. Generate the new queue after rearrangement.

## Retrieved Lessons
- **key-press-rearrangement**: Swaps the other color's cards based on the key's color position.
- **state-prediction-q07-h17**: Applies key press rules for rearranging other color cards based on key's position.
- **key-color-position-rearrangement**: Case-specific rules for rearranging cards when the key's color is in BOTH_RIGHT.

## Execution Checklist
1. **Identify key's color and case**: K3 (G) with BOTH_RIGHT.
2. **Locate other color's cards**: B (positions 1-2), R (positions 3-4).
3. **Apply rearrangement rule**: Swap R's to left half (positions 1-3), B's to right half (positions 4-6).
4. **Generate new queue**: [R23, R5, B94, B63, G4, G24].

## Cautions
- Ensure the key's color (G) is in BOTH_RIGHT positions (5-6).
- Verify that the other color's cards (B and R) are swapped to the left half.
- Confirm the queue reflects the correct rearrangement after the swap.
- Current observations and environment feedback always override this skill.