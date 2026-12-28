# Key-Driven Queue Rearrangement for K3 (Blue) with BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Blue) with BOTH_LEFT case, applying the rearrangement rule based on initial card positions.

## Possible Strategies
1. Identify the two Blue cards in the initial queue.
2. Apply the BOTH_LEFT rule for K3: move both Blue cards to the right half.
3. Swap the left Blue card with the first card in the right half (position 4), and the right Blue card with the second card in the right half (position 5).

## Retrieved Lessons
- **K3 (Blue) - BOTH_LEFT**: When both Blue cards are in the left half, they are moved to the right half by swapping with the first two cards in the right half (positions 4 and 5).
- **Example from state-prediction-q11-h06**: Blue cards in the left half are swapped with the first two right-half cards.

## Execution Checklist
1. **Identify Blue cards**: Locate B83 (position 1) and B40 (position 3).
2. **Apply BOTH_LEFT rule**: 
   - Swap B83 (position 1) with R63 (position 4).
   - Swap B40 (position 3) with R13 (position 5).
3. **Generate new queue**: 
   - Position 1: R63
   - Position 2: G28
   - Position 3: R13
   - Position 4: B83
   - Position 5: B40
   - Position 6: G84

## Cautions
- Assumes the rearrangement rule remains consistent across presses.
- Valid only for the specified color (B) and case (BOTH_LEFT).
- Current observations and environment feedback always override this skill.