# Key-Color Position Rearrangement for K1 (B) with SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generalize color-based card rearrangement logic across key presses (K1, K2, K3) based on position relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
- Identify the key's color (B) and its two cards in the queue.
- Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
- Apply the rearrangement rule for the key's color based on the determined position relationship.

## Retrieved Lessons
- **key-press-rearrangement**: Rearranges the key's color cards based on the position relationship (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q07-h17**: Identifies key press rules for K1 (B) and applies rearrangement for SPLIT case.

## Execution Checklist
1. **Identify B cards**: Locate both B cards in the current queue. In the given queue, B86 is at position 2 and B6 is at position 5.
2. **Confirm SPLIT case**: One B card is in the left half (position 2) and one in the right half (position 5), confirming the SPLIT case.
3. **Apply SPLIT rule**: Swap the B cards to adjacent positions in the right half. Move B86 from position 2 to 4 and B6 from position 5 to 5 (adjacent in the right half).
4. **Generate next_state**: Rearrange the queue by swapping the B cards to positions 4 and 5.

## Cautions
- Ensure the case is correctly identified as SPLIT and that the B cards are indeed split between the two halves.
- Do not assume other colors are involved in the rearrangement. Only the key's color cards are moved.
- Verify that the B cards are in adjacent positions in the right half after rearrangement.

Current observations and environment feedback always override this skill.