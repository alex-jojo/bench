# Color-Position Queue Rearrangement through K1 (G) Split Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) with SPLIT positional case, applying the rearrangement rule for G cards in split positions.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm their positions fall into SPLIT case (one in left half, one in right half).
3. Apply the SPLIT rule for K1 (G): move the right G card to the end of the queue and swap the left G card to the right half.

## Retrieved Lessons
- **color-position-queue-rearrangement**: General framework for color-based queue rearrangement.
- **state-prediction-q08-h20**: Specific rule for K1 (G) in SPLIT case: move right G to end, swap left G to right half.
- **state-prediction-q08-h17**: SPLIT case for K1 (G) involves swapping cards across halves.

## Execution Checklist
- **Locate G cards**: Identify positions of both G cards in the current queue.
- **Confirm SPLIT case**: Ensure one G card is in positions 1–3 (left half), the other in 4–6 (right half).
- **Apply SPLIT rule**: 
  - Move the right G card (position 4–6) to the end (position 6).
  - Swap the left G card (position 1–3) to the right half (position 4).
- **Verify result**: Ensure the queue reflects the rearrangement of G cards.

## Cautions
- The rearrangement rule depends on the case and key, which must be verified against the current queue state.
- Swapping must occur only when the case is SPLIT.
- If the queue remains unchanged, the rule may apply conditionally (e.g., if cards are already in target positions).

Current observations and environment feedback always override this skill.