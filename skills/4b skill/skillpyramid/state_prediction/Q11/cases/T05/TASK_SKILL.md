# Color-Driven Card Rearrangement Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To predict the queue state after pressing K3 (color B) with SPLIT case, ensuring accurate rearrangement based on card positions and key color rules.

## Possible Strategies
1. Identify the target color (B) and its two cards in the current queue.
2. Determine their positional relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
3. Apply the case-specific rearrangement rule for K3 (B) with SPLIT.
4. Compute the resulting queue after the rearrangement.

## Retrieved Lessons
- **Color-Position Mapping**: Use the SPLIT case rule to swap cards between halves when they are split.
- **Key Press Effects**: When pressing K3 (B) with SPLIT, the left card remains in the left half, and the right card moves to the right half (if not already there).
- **Consistent Rules**: The same key and case use consistent rearrangement logic, even if no visible change occurs.

## Execution Checklist
1. **Locate B cards**: Check the current queue for both B cards (B39 at position 1, B87 at position 5).
2. **Determine case**: B cards are split (one in left half, one in right half).
3. **Apply SPLIT rule**: Press K3 (B) with SPLIT case. The left B card (position 1) remains in the left half, and the right B card (position 5) stays in the right half.
4. **Compute result**: No visible change to the queue, as both B cards are already in the correct halves for SPLIT.

## Cautions
- Assumes consistent case rules for the same key/case combination.
- Valid only when the target color has exactly two cards in the queue.
- Pressing a key that leaves the queue unchanged still costs one action.
- Edge cases (e.g., untested split rules) may require further refinement.

Current observations and environment feedback always override this skill.