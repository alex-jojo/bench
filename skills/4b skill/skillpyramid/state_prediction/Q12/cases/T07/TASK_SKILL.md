# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Red) with the case BOTH_RIGHT, applying the color-based rearrangement rules for the target color and position.

## Possible Strategies
1. Identify the positions of the two Red (R) cards in the current queue.
2. Confirm they are in the RIGHT_HALF (positions 4-6) as per the case.
3. Apply the rearrangement rule for K3 (R) in BOTH_RIGHT: swap the two R cards with positions 1 and 5.
4. Output the resulting queue.

## Retrieved Lessons
- **color-based-key-driven-card-rearrangement-merged**: Defines the color-key mapping and case rules for rearrangement.
- **state-prediction-q12-h07**: Specifies that for K3 (R) in BOTH_RIGHT, the two R cards are swapped with positions 1 and 5.

## Execution Checklist
1. **Identify R Cards**: Locate both R cards in the current queue.
   - Current queue: G76 (1), B60 (2), B41 (3), R12 (4), G21 (5), R95 (6).
   - R cards are at positions 4 and 6 → BOTH_RIGHT case.

2. **Apply Rule for K3 (R) in BOTH_RIGHT**:
   - Swap R card at position 4 (R12) with position 1.
   - Swap R card at position 6 (R95) with position 5.

3. **Form New Queue**:
   - New positions: R12 (1), G76 (2), B60 (3), B41 (4), R95 (5), G21 (6).

## Cautions
- Pressing with already correct positions doesn't alter the queue. Ensure case rules are applied consistently.
- The rule for K3 (R) in BOTH_RIGHT is to swap the two R cards with positions 1 and 5, regardless of their initial positions.

Current observations and environment feedback always override this skill.